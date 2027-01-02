"""ADAPTIVE-SELECT-01: strategy choice pre-August only, paper spot proxy; no wagering/trading APIs."""
from collections import Counter,defaultdict
import concurrent.futures as cf,json,pathlib,zipfile
import numpy as np,pandas as pd
from replay import download,one_path
from break_even_replay import be_path
from entry_compare import indicators,summary
from flow_strength import signals,hourly
P=pathlib.Path(__file__).parent
ASSETS=('BTCUSDT','ETHUSDT','SOLUSDT');YEARS=(2022,2023,2024,2025,2026)
RULES=('panic','trend_pullback','donchian24','compression','rsi_recovery','volume_breakout','capitulation_reclaim','relative_leader','relative_laggard_reclaim')
def load_year(sym,y):
    frames=[]
    for m in (4,5,6,7,8):
        p=P/f'{sym}-5m-{y}-{m:02d}.zip'
        with zipfile.ZipFile(p) as z:
            f=pd.read_csv(z.open(z.namelist()[0]),header=None,usecols=[0,1,2,3,4,7,10],names=['ts','o','h','l','c','qv','taker_buy_qv'])
        t=f.ts.astype('int64');f.index=pd.to_datetime(t,unit='us' if t.iloc[0]>10**14 else 'ms',utc=True);frames.append(f.drop(columns='ts'))
    d=pd.concat(frames);want=pd.date_range(f'{y}-04-01',f'{y}-09-01',freq='5min',inclusive='left',tz='UTC')
    if not d.index.equals(want):raise ValueError(f'{sym} missing {len(want.difference(d.index))}, extra {len(d.index.difference(want))}, duplicates {d.index.duplicated().sum()}')
    if not (np.isfinite(d.values).all() and (d[['o','h','l','c']].values>0).all() and ((d.l<=d[['o','c']].min(axis=1))&(d.h>=d[['o','c']].max(axis=1))).all() and (d.qv>=0).all() and (d.taker_buy_qv>=0).all() and (d.taker_buy_qv<=d.qv+1e-6).all()):
        raise ValueError('invalid OHLC/volume')
    return d
def sim(d,h,rr,sym,y):
    s1,sf1=indicators(h);s2,sf2=signals(h,rr,sym);sig=pd.concat([s1.drop(columns='daily_control'),s2.drop(columns='daily_control')],axis=1)
    assert np.allclose(sf1,sf2,equal_nan=True)
    out={'train':[],'test':[]}
    for label,start,end in [('train',f'{y}-05-01',f'{y}-08-01'),('test',f'{y}-08-01',f'{y}-09-01')]:
        start=pd.Timestamp(start,tz='UTC');end=pd.Timestamp(end,tz='UTC')
        for rule in RULES:
            next_ok=start
            for t in h.index[sig[rule]]:
                t0=t+pd.Timedelta(hours=1);due=t0+pd.Timedelta(hours=24)
                if t0<next_ok or due>end or not (0<sf1[t]<.5):continue
                a=d.loc[t0:due-pd.Timedelta(minutes=5),['o','h','l','c']].values
                if len(a)!=288:raise ValueError('path gap')
                e=a[0,0];step=e*sf1[t];next_ok=due
                out[label].append({'sym':sym,'year':y,'rule':rule,'entry_time':t0.isoformat(),'be':be_path(a,e,step,'be_ladder'),'time':dict(zip(('gross','reason','armed'),one_path(a,e,step,'time')))})
    return out
def select(train):
    # This selector never reads August rows. Family of nine, central 99.5% interval.
    scores={}
    for k in RULES:
        x=[r for r in train if r['rule']==k];z=summary(x);g=defaultdict(list)
        for r in x:g[r['entry_time'][:10]].append(100*r['be']['gross']-.2)
        if len(g)>1:
            a=np.array([(len(v),sum(v)) for v in g.values()]);rng=np.random.default_rng(20270102);i=rng.integers(len(a),size=(10000,len(a)));b=a[i,1].sum(axis=1)/a[i,0].sum(axis=1);z['lower99_5']=float(np.quantile(b,.0025))
        z['eligible']=z['n']>=30 and z['dates']>=20
        z['qualified']=bool(z['eligible'] and z['net100_pct']>0 and z.get('lower99_5',-1)>0)
        scores[k]=z
    elig=[k for k in RULES if scores[k]['eligible']]
    naive=max(elig,key=lambda k:scores[k]['net20_pct']) if elig else None
    qual=[k for k in RULES if scores[k]['qualified']]
    strict=max(qual,key=lambda k:scores[k]['lower99_5']) if qual else None
    return strict,naive,scores
if __name__=='__main__':
    assert select([])[:2]==(None,None)
    specs=[(s,y,m) for s in ASSETS for y in YEARS for m in (4,5,6,7,8)]
    with cf.ThreadPoolExecutor(max_workers=6) as ex:sources=dict(ex.map(download,specs))
    print('archive status',Counter(v['status'] for v in sources.values()),flush=True)
    folds={};strict_rows=[];naive_rows=[];excluded={}
    for y in YEARS:
        if any(sources[(s,y,m)]['status']!='verified' for s in ASSETS for m in (4,5,6,7,8)):
            excluded[str(y)]='missing archive/checksum';continue
        try:
            d={s:load_year(s,y) for s in ASSETS};hh={s:hourly(d[s]) for s in ASSETS};c=pd.DataFrame({s:hh[s].c for s in ASSETS});rr=c/c.shift(24)-1
            train=[];test=[]
            for s in ASSETS:
                d0=sim(d[s],hh[s],rr,s,y);train.extend(d0['train']);test.extend(d0['test'])
            # Calendar split; last trade must fully close before Aug1.
            assert all(pd.Timestamp(r['entry_time'])+pd.Timedelta(hours=24)<=pd.Timestamp(f'{y}-08-01',tz='UTC') for r in train)
            strict,naive,scores=select(train)
            sr=[r for r in test if r['rule']==strict];nr=[r for r in test if r['rule']==naive];strict_rows.extend(sr);naive_rows.extend(nr)
            folds[str(y)]={'training':scores,'strict_pick':strict,'naive_pick':naive,'strict_test':summary(sr,True),'naive_test':summary(nr,True),'available_test':{k:summary([r for r in test if r['rule']==k]) for k in RULES}}
        except Exception as ex:excluded[str(y)]=str(ex)
    report={'definition':'May-July per year training after April warmup, August forward fold. Nine pre-existing entry rules, same fixed BE ladder. Strict select highest 99.5% date-block lower bound among >=30 trades >=20 dates, positive net100 and lower bound >0. No qualifying rule means no trade. Comparator simply chooses training best net20 among same sample gate. August never used in selection. Five yearly folds 2022-26. No live execution or promotion.','sources':{str(k):v for k,v in sources.items()},'excluded':excluded,'folds':folds,'strict_all':summary(strict_rows,True),'naive_all':summary(naive_rows,True)}
    (P/'adaptive_selector.json').write_text(json.dumps(report,indent=2,allow_nan=False)+'\n')
    print(json.dumps({'excluded':excluded,'folds':{yr:{k:v[k] for k in ('strict_pick','naive_pick','strict_test','naive_test')} for yr,v in folds.items()},'strict_all':report['strict_all'],'naive_all':report['naive_all']},indent=2),flush=True)
