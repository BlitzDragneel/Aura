"""PROFIT-LOCK-02: prospective fixed historical spot proxy; no exchange or order APIs.
The two new calendar blocks April and November 2022-26 are frozen before scoring.
2026 archive availability may differ. No retuning or imputation.
"""
import concurrent.futures as cf, json, pathlib, zipfile
from collections import Counter, defaultdict
import numpy as np
import pandas as pd
from replay import download, one_path
P=pathlib.Path(__file__).parent
SYMS=('BTCUSDT','ETHUSDT','SOLUSDT')
YEARS=(2022,2023,2024,2025,2026)
MONTHS=(4,11)
COST=.002
MODES=('time','ratchet','be_only','be_ladder')
def load(sym,year,month):
    chunks=[]
    for m in (month-1,month):
        p=P/f'{sym}-5m-{year}-{m:02d}.zip'
        with zipfile.ZipFile(p) as z:
            f=pd.read_csv(z.open(z.namelist()[0]),header=None,usecols=[0,1,2,3,4],names=['ts','o','h','l','c'])
        t=f.ts.astype('int64');f.index=pd.to_datetime(t,unit='us' if t.iloc[0]>10**14 else 'ms',utc=True);chunks.append(f.drop(columns='ts'))
    d=pd.concat(chunks)
    want=pd.date_range(f'{year}-{month-1:02d}-01',f'{year}-{month+1:02d}-01',freq='5min',inclusive='left',tz='UTC')
    if not d.index.equals(want):raise ValueError(f'gap/duplicate: missing {len(want.difference(d.index))}; extra {len(d.index.difference(want))}; dup {d.index.duplicated().sum()}')
    if not (np.isfinite(d.values).all() and (d.values>0).all() and ((d.l<=d[['o','c']].min(axis=1)) & (d.h>=d[['o','c']].max(axis=1))).all()):
        raise ValueError('invalid OHLC')
    return d
def be_path(a,entry,step,mode,cost=COST):
    if mode not in ('be_only','be_ladder'):raise ValueError('mode')
    stop=entry-step; armed=0; reached=0; be=entry*(1+cost)
    for o,h,l,c in a:
        if l<=stop:
            return dict(gross=min(o,stop)/entry-1,reason='stop',armed=armed,reached=reached)
        n=min(3,max(0,int(np.floor((h-entry)/step+1e-10))))
        reached=max(reached,n)
        # Old stop checked first, new stop effective only on next candle.
        # Never set a stop higher than a completed candle's high.
        if n>=1 and h>=be:
            if mode=='be_only':new=max(stop,be)
            else:new=max(stop,be,entry+max(0,n-1)*step)
            stop=new;armed=max(armed,n)
    return dict(gross=a[-1][3]/entry-1,reason='timeout',armed=armed,reached=reached)
def simulate(d,sym,year,month):
    h=d.resample('1h').agg({'o':'first','h':'max','l':'min','c':'last'})
    r=h.c/h.c.shift(24)-1
    q=r.shift(1).rolling(720,min_periods=720).quantile(.10)
    sf=((h.h-h.l)/h.c).rolling(336,min_periods=336).mean()*.5*np.sqrt(24)
    out=[];next_ok=pd.Timestamp(f'{year}-{month:02d}-01',tz='UTC');end=pd.Timestamp(f'{year}-{month+1:02d}-01',tz='UTC')
    for t in h.index:
        t0=t+pd.Timedelta(hours=1);due=t0+pd.Timedelta(hours=24)
        if t0<next_ok or due>end or not (np.isfinite(q[t]) and r[t]<=q[t] and r[t]<0 and 0<sf[t]<.5):continue
        bar=d.loc[t0:due-pd.Timedelta(minutes=5)].values
        if len(bar)!=288:raise ValueError('incomplete 24h path')
        entry=bar[0][0];step=entry*sf[t];next_ok=due
        result={k:dict(zip(('gross','reason','armed'),one_path(bar,entry,step,k))) for k in ('time','ratchet')}
        for k in ('be_only','be_ladder'):result[k]=be_path(bar,entry,step,k)
        out.append({'sym':sym,'year':year,'month':month,'entry_time':t0.isoformat(),'risk_pct':float(step/entry*100),'returns':result})
    return out
def stats(rows):
    d={}
    for k in MODES:
        v=np.array([r['returns'][k]['gross'] for r in rows],float)
        d[k]={'n':len(v),'net20_pct':float(v.mean()*100-.2) if len(v) else None,'net100_pct':float(v.mean()*100-1) if len(v) else None,'wins20':int(sum(v>.00200001)),'flat20':int(sum(abs(v-.002)<=1e-8)),'loss20':int(sum(v<.00199999)),'worst_net20_pct':float(v.min()*100-.2) if len(v) else None,'armed':sum(r['returns'][k]['armed']>0 for r in rows),'reached_tp2':sum(r['returns'][k].get('reached',0)>=2 for r in rows),'reached_tp3':sum(r['returns'][k].get('reached',0)>=3 for r in rows)}
    return d
def paired(rows):
    days=defaultdict(list)
    for r in rows:days[r['entry_time'][:10]].append(r)
    rng=np.random.default_rng(20270102);out={}
    for k in ('ratchet','be_only','be_ladder'):
        if not rows:continue
        d=np.array([100*(r['returns'][k]['gross']-r['returns']['time']['gross']) for r in rows])
        g=np.array([(len(v),sum(100*(r['returns'][k]['gross']-r['returns']['time']['gross']) for r in v)) for v in days.values()])
        i=rng.integers(len(g),size=(10000,len(g)));boot=g[i,1].sum(axis=1)/g[i,0].sum(axis=1)
        out[k]={'delta_pct':float(d.mean()),'date_cluster_95_pct':np.quantile(boot,[.025,.975]).tolist(),'dates':len(g)}
    return out
def fixtures():
    e=100;s=2
    assert abs(be_path(np.array([[100,103,99,102],[102,103,100,101]]),e,s,'be_only')['gross']-.002)<1e-9
    a=np.array([[100,103,99,102],[102,104.2,101,104],[104,107,103,106],[106,108,105,107]])
    assert be_path(a,e,s,'be_only')['reached']==3 and be_path(a,e,s,'be_only')['reason']=='timeout'
    assert be_path(a,e,s,'be_ladder')['reached']==3
    assert abs(be_path(np.array([[100,103,99,102],[99,101,98,100]]),e,s,'be_only')['gross']+.01)<1e-9
    assert be_path(np.array([[100,103,97,102]]),e,s,'be_only')['armed']==0
    assert abs(be_path(np.array([[100,105,99,104],[104,105,101,102]]),e,s,'be_ladder')['gross']-.02)<1e-9
    assert be_path(np.array([[100,100.15,99.95,100.1]]),e,.1,'be_only')['armed']==0
    print('7 synthetic checks passed',flush=True)
if __name__=='__main__':
    fixtures()
    specs=[(s,y,m) for s in SYMS for y in YEARS for block in MONTHS for m in (block-1,block)]
    with cf.ThreadPoolExecutor(max_workers=6) as ex:sources=dict(ex.map(download,specs))
    print('archive status',Counter(v['status'] for v in sources.values()),flush=True)
    rows=[];cells={}
    for s in SYMS:
        for y in YEARS:
            for m in MONTHS:
                key=f'{s}/{y}-{m:02d}'
                if any(sources[(s,y,x)]['status']!='verified' for x in (m-1,m)):
                    cells[key]={'status':'unavailable','reason':'archive acquisition/checksum'};continue
                try:rr=simulate(load(s,y,m),s,y,m);rows.extend(rr);cells[key]=stats(rr)
                except Exception as exc:cells[key]={'status':'unavailable','reason':str(exc)}
    report={'definition':'Same fixed panic proxy entry as PROFIT-LOCK-01. BTC/ETH/SOL April and November 2022–26, prior month warmup. Spot 1x, no funding. Initial guide stop; once 1R hit, stop raised to entry + 20bp effective next candle; BE-only leaves upside uncapped, BE-ladder after 2R/3R protects 1R/2R. Gaps may lose. Old stop first. Same entry/24h schedule all modes. Additional 100bp stress uses unchanged 20bp stop. No tuning.','sources':{str(k):v for k,v in sources.items()},'cells':cells,'by_year':{str(y):stats([r for r in rows if r['year']==y]) for y in YEARS},'by_month':{str(m):stats([r for r in rows if r['month']==m]) for m in MONTHS},'all':stats(rows),'paired':paired(rows),'rows':rows}
    (P/'break_even_replay.json').write_text(json.dumps(report,indent=2,allow_nan=False)+'\n')
    print(json.dumps({'all':report['all'],'paired':report['paired'],'year':{k:{z:round(v['net20_pct'],5) if v['net20_pct'] is not None else None for z,v in q.items()} for k,q in report['by_year'].items()},'month':{k:{z:round(v['net20_pct'],5) if v['net20_pct'] is not None else None for z,v in q.items()} for k,q in report['by_month'].items()},'unavailable':{k:v for k,v in cells.items() if 'status'in v}},indent=2),flush=True)
