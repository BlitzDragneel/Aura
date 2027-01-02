"""ADAPTIVE-SELECT-02: locked independent asset and calendar replications; 1x spot equity diagnostic only."""
import concurrent.futures as cf,json,pathlib,zipfile
from collections import Counter
import numpy as np,pandas as pd
from replay import download,one_path
from break_even_replay import be_path
from entry_compare import indicators,summary
from flow_strength import signals,hourly
from adaptive_selector import select,RULES
P=pathlib.Path(__file__).parent
BLOCKS=(('new_assets_aug',('XRPUSDT','ADAUSDT','LINKUSDT'),(2022,2023,2024,2025,2026),8),
        ('new_dates_dec',('BTCUSDT','ETHUSDT','SOLUSDT'),(2022,2023,2024,2025),12))
def dates(y,m):
    return pd.Timestamp(f'{y}-{m-4:02d}-01',tz='UTC'),pd.Timestamp(f'{y}-{m-3:02d}-01',tz='UTC'),pd.Timestamp(f'{y}-{m:02d}-01',tz='UTC'),pd.Timestamp(f'{y}-{m:02d}-01',tz='UTC')+pd.DateOffset(months=1)
def load_block(sym,y,m):
    frames=[]
    for j in range(m-4,m+1):
        with zipfile.ZipFile(P/f'{sym}-5m-{y}-{j:02d}.zip') as z:
            f=pd.read_csv(z.open(z.namelist()[0]),header=None,usecols=[0,1,2,3,4,7,10],names=['ts','o','h','l','c','qv','taker_buy_qv'])
        t=f.ts.astype('int64');f.index=pd.to_datetime(t,unit='us' if t.iloc[0]>10**14 else 'ms',utc=True);frames.append(f.drop(columns='ts'))
    d=pd.concat(frames);warm,train,test,end=dates(y,m);want=pd.date_range(warm,end,freq='5min',inclusive='left',tz='UTC')
    if not d.index.equals(want):raise ValueError(f'{sym} missing {len(want.difference(d.index))}, extra {len(d.index.difference(want))}, dup {d.index.duplicated().sum()}')
    if not (np.isfinite(d.values).all() and (d[['o','h','l','c']].values>0).all() and ((d.l<=d[['o','c']].min(axis=1))&(d.h>=d[['o','c']].max(axis=1))).all() and (d.qv>=0).all() and (d.taker_buy_qv>=0).all() and (d.taker_buy_qv<=d.qv+1e-6).all()):
        raise ValueError('invalid OHLC/volume')
    return d
def timed_exit(a,entry,step,at):
    stop=entry-step;armed=0
    for j,(o,h,l,c) in enumerate(a):
        start=at+pd.Timedelta(minutes=5*j)
        if l<=stop:return float(min(o,stop)),start if o<=stop else start+pd.Timedelta(minutes=5)
        n=min(3,max(0,int(np.floor((h-entry)/step+1e-10))))
        if n>=1 and h>=entry*1.002:stop=max(stop,entry*1.002,entry+max(0,n-1)*step);armed=max(armed,n)
    return float(a[-1,3]),at+pd.Timedelta(hours=24)
def simulate(d,h,rr,sym,y,m):
    s1,sf=indicators(h);s2,sf2=signals(h,rr,sym)
    assert np.allclose(sf,sf2,equal_nan=True)
    sig=pd.concat([s1.drop(columns='daily_control'),s2.drop(columns='daily_control')],axis=1)
    warm,tr,te,end=dates(y,m);out={'train':[],'test':[]}
    for label,start,finish in [('train',tr,te),('test',te,end)]:
        for rule in RULES:
            next_ok=start
            for t in h.index[sig[rule]]:
                t0=t+pd.Timedelta(hours=1);due=t0+pd.Timedelta(hours=24)
                if t0<next_ok or due>finish or not (0<sf[t]<.5):continue
                a=d.loc[t0:due-pd.Timedelta(minutes=5),['o','h','l','c']].values
                assert len(a)==288
                e=a[0,0];step=e*sf[t];next_ok=due
                be=be_path(a,e,step,'be_ladder');ep,et=timed_exit(a,e,step,t0)
                assert abs(ep/e-1-be['gross'])<1e-10
                out[label].append({'sym':sym,'year':y,'rule':rule,'entry_time':t0.isoformat(),'exit_time':et.isoformat(),'entry_px':float(e),'exit_px':ep,'be':be,'time':dict(zip(('gross','reason','armed'),one_path(a,e,step,'time')))})
    return out
def mark_daily(rows,data,assets,start,end):
    # Three non-overlapping 1/3 sleeves, no leverage, each pays 10bp of entry
    # notional at entry and another 10bp at exit, compounds independently.
    marks=pd.date_range(start,end,freq='1d');sleeves=[]
    for sym in assets:
        rr=sorted([r for r in rows if r['sym']==sym],key=lambda x:x['entry_time']);cash=1/len(assets);idx=0;open_pos=None;v=[cash]
        for t in marks[1:]:
            while True:
                if open_pos:
                    if open_pos[0]<=t:
                        _,qty,ep,ex=open_pos;cash=qty*ex-qty*ep*.001;open_pos=None
                    else:break
                if idx>=len(rr) or pd.Timestamp(rr[idx]['entry_time'])>=t:break
                r=rr[idx];idx+=1;ep=r['entry_px'];qty=cash/(ep*1.001);open_pos=(pd.Timestamp(r['exit_time']),qty,ep,r['exit_px']);cash=0.
            if open_pos:
                _,qty,_,_=open_pos;mark=float(data[sym].loc[t-pd.Timedelta(minutes=5),'c']);v.append(qty*mark)
            else:v.append(cash)
        sleeves.append(v)
    eq=np.sum(np.array(sleeves),axis=0);ret=100*(eq[1:]/eq[:-1]-1);dd=100*(eq/np.maximum.accumulate(eq)-1)
    return {'days':len(ret),'max_daily_pct':float(ret.max()),'min_daily_pct':float(ret.min()),'positive_days':int(sum(ret>1e-8)),'days_ge20':int(sum(ret>=20)),'days_ge60':int(sum(ret>=60)),'end_return_pct':float((eq[-1]-1)*100),'daily_close_drawdown_pct':float(dd.min()),'daily_pct':ret.tolist()}
if __name__=='__main__':
    # No selected trades => no account movement, but economic trade mean undefined.
    a={'X':pd.DataFrame({'c':[100.]},index=[pd.Timestamp('2022-01-01T23:55Z')])}
    assert mark_daily([],a,('X',),pd.Timestamp('2022-01-01T00Z'),pd.Timestamp('2022-01-02T00Z'))['max_daily_pct']==0
    specs=sorted({(s,y,j) for name,assets,years,m in BLOCKS for s in assets for y in years for j in range(m-4,m+1)})
    with cf.ThreadPoolExecutor(max_workers=6) as ex:sources=dict(ex.map(download,specs))
    print('archive status',Counter(v['status'] for v in sources.values()),flush=True)
    reports={};total={}
    for name,assets,years,m in BLOCKS:
        folds={};excluded={};strict_rows=[];naive_rows=[];daily_weak=[];daily_strict=[]
        for y in years:
            if any(sources[(s,y,j)]['status']!='verified' for s in assets for j in range(m-4,m+1)):excluded[str(y)]='missing archive/checksum';continue
            try:
                d={s:load_block(s,y,m) for s in assets};hh={s:hourly(d[s]) for s in assets};c=pd.DataFrame({s:hh[s].c for s in assets});rr=c/c.shift(24)-1
                tr=[];te=[]
                for s in assets:
                    z=simulate(d[s],hh[s],rr,s,y,m);tr.extend(z['train']);te.extend(z['test'])
                _,tstart,held,end=dates(y,m);assert all(pd.Timestamp(r['exit_time'])<=held for r in tr)
                sp,npick,scores=select(tr);sr=[r for r in te if r['rule']==sp];nr=[r for r in te if r['rule']==npick]
                ds=mark_daily(sr,d,assets,held,end);dn=mark_daily(nr,d,assets,held,end)
                folds[str(y)]={'strict_pick':sp,'weak_pick':npick,'training':scores,'strict_test':summary(sr,True),'weak_test':summary(nr,True),'strict_account':ds,'weak_account':dn}
                strict_rows.extend(sr);naive_rows.extend(nr);daily_weak.extend(dn['daily_pct']);daily_strict.extend(ds['daily_pct'])
            except Exception as e:excluded[str(y)]=str(e)
        def days(v):
            if not v:return {'days':0}
            return {'days':len(v),'max_daily_pct':max(v),'min_daily_pct':min(v),'days_ge20':sum(x>=20 for x in v),'days_ge60':sum(x>=60 for x in v),'positive_days':sum(x>1e-8 for x in v)}
        reports[name]={'excluded':excluded,'folds':folds,'strict_all':summary(strict_rows,True),'weak_all':summary(naive_rows,True),'strict_daily':days(daily_strict),'weak_daily':days(daily_weak)}
    report={'definition':'Replication without retuning. XRP/ADA/LINK August2022–26 (new assets, same dates), BTC/ETH/SOL December2022–25 (new dates; 2026 Dec not included to avoid publication uncertainty). Four months pre-held = 1 warmup +3 training; strict and weak selectors imported unchanged. 1x, 3 equal sleeves with independent compounding, 20bp entry-notional round-trip model, daily close marks; no leverage or real orders.','sources':{str(k):v for k,v in sources.items()},'reports':reports}
    (P/'adaptive_replication.json').write_text(json.dumps(report,indent=2,allow_nan=False)+'\n')
    print(json.dumps({k:{'excluded':v['excluded'],'strict_all':v['strict_all'],'weak_all':v['weak_all'],'strict_daily':v['strict_daily'],'weak_daily':v['weak_daily'],'picks':{y:{'strict':z['strict_pick'],'weak':z['weak_pick'],'net20':z['weak_test']['net20_pct'],'account':z['weak_account']['end_return_pct']} for y,z in v['folds'].items()}} for k,v in reports.items()},indent=2),flush=True)
