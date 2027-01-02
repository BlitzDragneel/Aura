"""CONTEXT-SELECT-01, fixed before ADAPTIVE-SELECT-02 outcomes.
Setup-level strategy choice, 4 causal market regimes, no duplicate asset exposure.
No live trading/devices; research-only spot proxy.
"""
import json,pathlib
from collections import defaultdict
import numpy as np,pandas as pd
from adaptive_replication import BLOCKS,dates,load_block,mark_daily,timed_exit
from adaptive_selector import RULES
from flow_strength import hourly,signals
from entry_compare import indicators,summary
from break_even_replay import be_path
from replay import one_path
P=pathlib.Path(__file__).parent
REGIMES=('up_high','up_low','down_high','down_low')
def contexts(rr):
    broad=rr.median(axis=1);ref=broad.abs().shift(1).rolling(168,min_periods=168).median()
    x=pd.Series(index=rr.index,dtype='object');valid=broad.notna()&ref.notna()
    x.loc[valid]=np.where(broad[valid]>=0,'up','down')+'_'+np.where(broad[valid].abs()>=ref[valid],'high','low')
    return x
def all_paths(d,h,rr,reg,sym,y,m):
    s1,sf=indicators(h);s2,sf2=signals(h,rr,sym);assert np.allclose(sf,sf2,equal_nan=True)
    sig=pd.concat([s1.drop(columns='daily_control'),s2.drop(columns='daily_control')],axis=1)
    _,tr,te,end=dates(y,m);out={'train':[],'test':[]}
    for label,start,finish in [('train',tr,te),('test',te,end)]:
        hold=label=='train'
        for rule in RULES:
            next_ok=start
            for t in h.index[sig[rule]]:
                t0=t+pd.Timedelta(hours=1);due=t0+pd.Timedelta(hours=24)
                if t0<start or (hold and t0<next_ok) or due>finish or not(0<sf[t]<.5) or reg[t] not in REGIMES:continue
                a=d.loc[t0:due-pd.Timedelta(minutes=5),['o','h','l','c']].values
                assert len(a)==288
                e=a[0,0];step=e*sf[t];next_ok=due
                be=be_path(a,e,step,'be_ladder');ep,et=timed_exit(a,e,step,t0);assert abs(ep/e-1-be['gross'])<1e-10
                out[label].append({'sym':sym,'year':y,'rule':rule,'regime':reg[t],'entry_time':t0.isoformat(),'exit_time':et.isoformat(),'entry_px':float(e),'exit_px':ep,'be':be,'time':dict(zip(('gross','reason','armed'),one_path(a,e,step,'time')))})
    return out
def calibrate(train):
    scores={}
    for r in RULES:
        for regime in REGIMES:
            x=[z for z in train if z['rule']==r and z['regime']==regime];s=summary(x);groups=defaultdict(list)
            for z in x:groups[z['entry_time'][:10]].append(100*z['be']['gross']-.2)
            if len(groups)>1:
                g=np.array([(len(q),sum(q)) for q in groups.values()]);rng=np.random.default_rng(20270102);i=rng.integers(len(g),size=(10000,len(g)));b=g[i,1].sum(axis=1)/g[i,0].sum(axis=1);s['lower99_9']=float(np.quantile(b,.0005))
            s['sample_gate']=s['n']>=30 and s['dates']>=20
            s['weak_gate']=bool(s['sample_gate'] and s['net20_pct']>0)
            s['strict_gate']=bool(s['sample_gate'] and s['net100_pct']>0 and s.get('lower99_9',-1)>0)
            scores[(r,regime)]=s
    return scores
def choose(candidates,scores,mode):
    if mode not in ('weak','strict'):raise ValueError(mode)
    gate=mode+'_gate';key='net20_pct' if mode=='weak' else 'lower99_9'
    groups=defaultdict(list)
    for r in candidates:groups[(r['entry_time'],r['sym'])].append(r)
    next_ok={};selected=[];rejected={'no_eligible':0,'asset_embargo':0,'duplicate_strategy':0}
    for (t,sym),g in sorted(groups.items()):
        ts=pd.Timestamp(t)
        if ts<next_ok.get(sym,pd.Timestamp('1970-01-01',tz='UTC')):
            rejected['asset_embargo']+=len(g);continue
        eligible=[r for r in g if scores[(r['rule'],r['regime'])][gate]]
        if not eligible:rejected['no_eligible']+=len(g);continue
        chosen=max(eligible,key=lambda r:(scores[(r['rule'],r['regime'])][key],-RULES.index(r['rule'])))
        selected.append(chosen);next_ok[sym]=ts+pd.Timedelta(hours=24);rejected['duplicate_strategy']+=len(g)-1
    return selected,rejected
def fixture():
    idx=pd.date_range('2022-01-01',periods=300,freq='1h',tz='UTC');r=pd.DataFrame(0.,index=idx,columns=['A','B','C']);a=contexts(r);r.iloc[-1]=[.05,.05,.05];b=contexts(r);assert a.iloc[:-1].equals(b.iloc[:-1])
    s=calibrate([]);assert not any(x['weak_gate'] or x['strict_gate'] for x in s.values())
    base={'sym':'A','entry_time':'2024-08-01T00:00:00+00:00','rule':RULES[0],'regime':REGIMES[0]};s[(RULES[0],REGIMES[0])].update(weak_gate=True,net20_pct=1)
    other=dict(base,rule=RULES[1]);s[(RULES[1],REGIMES[0])].update(weak_gate=True,net20_pct=2)
    later=dict(base,entry_time='2024-08-01T01:00:00+00:00')
    chosen,rej=choose([base,other,later],s,'weak');assert len(chosen)==1 and chosen[0]['rule']==RULES[1] and rej['asset_embargo']==1
    print('3 causal/selection assertions passed',flush=True)
if __name__=='__main__':
    fixture()
    # Reuse the already-fetched, checksum-verified replication archives only.
    prior=json.loads((P/'adaptive_replication.json').read_text())
    report={}
    for name,assets,years,m in BLOCKS:
        folds={};excluded={};combined={'strict':[],'weak':[]};daily={'strict':[],'weak':[]}
        for y in years:
            if str(y) in prior['reports'][name]['excluded']:
                excluded[str(y)]=prior['reports'][name]['excluded'][str(y)];continue
            try:
                d={s:load_block(s,y,m) for s in assets};hh={s:hourly(d[s]) for s in assets};c=pd.DataFrame({s:hh[s].c for s in assets});rr=c/c.shift(24)-1;reg=contexts(rr)
                train=[];test=[]
                for s in assets:
                    q=all_paths(d[s],hh[s],rr,reg,s,y,m);train.extend(q['train']);test.extend(q['test'])
                _,tr,te,end=dates(y,m);assert all(pd.Timestamp(r['exit_time'])<=te for r in train)
                scores=calibrate(train);fold={'calibration':{'|'.join(k):v for k,v in scores.items()},'candidate_rows':len(test),'candidate_groups':len({(x['entry_time'],x['sym']) for x in test})}
                for mode in ('strict','weak'):
                    sel,rej=choose(test,scores,mode);account=mark_daily(sel,d,assets,te,end)
                    combined[mode].extend(sel);daily[mode].extend(account['daily_pct'])
                    fold[mode]={'qualified_cells':sum(v[mode+'_gate'] for v in scores.values()),'test':summary(sel,True),'account':account,'rejected':rej,'strategies':dict(__import__('collections').Counter(x['rule'] for x in sel))}
                folds[str(y)]=fold
            except Exception as e:excluded[str(y)]=str(e)
        def agg(mode):
            ret=daily[mode];return {'trade':summary(combined[mode],True),'daily':{'days':len(ret),'max':max(ret) if ret else None,'min':min(ret) if ret else None,'ge20':sum(x>=20 for x in ret),'ge60':sum(x>=60 for x in ret),'positive':sum(x>1e-8 for x in ret)}}
        report[name]={'excluded':excluded,'folds':folds,'strict_all':agg('strict'),'weak_all':agg('weak')}
    r={'definition':'New-asset August and new-date December folds same as ADAPTIVE-SELECT-02, frozen before its outcomes. Nine fixed entries; broad median 24h return sign × absolute magnitude above/below prior168h median. Train only prior three months. Per setup select best eligible cell, prewritten thresholds. Weak needs positive prior net20 and >=30 trades/20 dates. Strict also stress100 positive and 99.9% lower >0. One trade per asset per 24h (even if closed sooner), overlaps blocked; up to 3 equal 1x spot sleeves. No real orders, no threshold tuning.','source_manifest':'adaptive_replication.json','reports':report}
    (P/'context_selector.json').write_text(json.dumps(r,indent=2,allow_nan=False)+'\n')
    print(json.dumps({k:{'excluded':v['excluded'],'strict_all':v['strict_all'],'weak_all':v['weak_all'],'folds':{y:{'strict_cells':z['strict']['qualified_cells'],'weak_cells':z['weak']['qualified_cells'],'weak_n':z['weak']['test']['n'],'weak_return':z['weak']['test']['net20_pct'],'max_day':z['weak']['account']['max_daily_pct']} for y,z in v['folds'].items()}} for k,v in report.items()},indent=2),flush=True)
