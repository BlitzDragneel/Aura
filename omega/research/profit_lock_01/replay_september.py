import concurrent.futures as cf, io, json, hashlib, pathlib, urllib.request, zipfile
import pandas as pd, numpy as np
from collections import Counter
P=pathlib.Path(__file__).parent
BASE='https://data.binance.vision/data/spot/monthly/klines'
ASSETS=('BTCUSDT','ETHUSDT','SOLUSDT'); YEARS=(2021,2022,2023,2024,2025)
def download(spec):
    sym,year,month=spec; name=f'{sym}-5m-{year}-{month:02d}.zip'; url=f'{BASE}/{sym}/5m/{name}'; p=P/name
    try:
        if not p.exists(): p.write_bytes(urllib.request.urlopen(url,timeout=20).read())
        expected=urllib.request.urlopen(url+'.CHECKSUM',timeout=20).read().decode().split()[0]
        actual=hashlib.sha256(p.read_bytes()).hexdigest()
        if actual!=expected: raise ValueError('archive hash mismatch')
        return (spec,{'sha256':actual,'url':url,'status':'verified'})
    except Exception as e:return(spec,{'status':'error','reason':str(e),'url':url})
def load(sym,year):
    frames=[]
    for month in (8,9):
        p=P/f'{sym}-5m-{year}-{month:02d}.zip'
        with zipfile.ZipFile(p) as z:
            f=pd.read_csv(z.open(z.namelist()[0]),header=None,usecols=[0,1,2,3,4],names=['ts','o','h','l','c'])
        t=f.ts.astype('int64');f.index=pd.to_datetime(t,unit='us' if t.iloc[0]>10**14 else 'ms',utc=True);frames.append(f.drop(columns='ts'))
    d=pd.concat(frames); want=pd.date_range(f'{year}-08-01',f'{year}-10-01',freq='5min',inclusive='left',tz='UTC')
    assert d.index.equals(want) and np.isfinite(d.values).all() and (d.values>0).all()
    assert ((d.l<=d[['o','c']].min(axis=1)) & (d.h>=d[['o','c']].max(axis=1))).all()
    return d
def one_path(a,entry,step,kind):
    stop=entry*.5 if kind in ('time','tp1') else entry-step
    max_armed=0
    for o,h,l,c in a:
        if l<=stop: return min(o,stop)/entry-1,'stop',max_armed
        if kind in ('tp1','bracket') and h>=entry+step: return step/entry,'tp1',1
        if kind=='ratchet':
            # At TP1, the next bar's protective stop is TP1; then stair-step to TP2/TP3.
            n=min(3,max(0,int(np.floor((h-entry)/step+1e-10))))
            if n>max_armed: max_armed=n; stop=max(stop,entry+n*step)
    return a[-1][3]/entry-1,'timeout',max_armed
def simulate(d,sym,year):
    h=d.resample('1h').agg({'o':'first','h':'max','l':'min','c':'last'})
    r=h.c/h.c.shift(24)-1
    q=r.shift(1).rolling(720,min_periods=720).quantile(.10)
    step_frac=((h.h-h.l)/h.c).rolling(336,min_periods=336).mean()*.5*np.sqrt(24)
    out=[];next_ok=pd.Timestamp(f'{year}-09-01',tz='UTC');end=pd.Timestamp(f'{year}-10-01',tz='UTC')
    for t in h.index:
        t0=t+pd.Timedelta(hours=1); due=t0+pd.Timedelta(hours=24)
        if t0<next_ok or due>end or not (np.isfinite(q[t]) and r[t]<=q[t] and r[t]<0 and 0<step_frac[t]<.5):continue
        bar=d.loc[t0:due-pd.Timedelta(minutes=5)].values
        if len(bar)!=288:raise ValueError('missing path')
        entry=bar[0][0];step=entry*step_frac[t];next_ok=due
        out.append({'sym':sym,'year':year,'entry_time':t0.isoformat(),'r24':float(r[t]),'q10':float(q[t]),'risk_pct':float(step/entry*100),'returns':{k:dict(zip(('gross','reason','armed'),one_path(bar,entry,step,k))) for k in ('time','tp1','bracket','ratchet')}})
    return out
def stats(rows):
    a={}
    for k in ('time','tp1','bracket','ratchet'):
        v=np.array([x['returns'][k]['gross'] for x in rows],float)
        a[k]={'n':len(v),'gross_pct':float(v.mean()*100) if len(v) else None,'net20_pct':float(v.mean()*100-.2) if len(v) else None,'net100_pct':float(v.mean()*100-1) if len(v) else None,'wins20':int(sum(v>.002)),'worst_pct':float(v.min()*100) if len(v) else None,'tp_or_armed':sum(x['returns'][k]['armed']>0 for x in rows)}
    return a
if __name__=='__main__':
    assert one_path(np.array([[100,103,99,102],[101,102,100,101]]),100,2,'ratchet')==(0.010000000000000009,'stop',1)
    assert one_path(np.array([[100,104,97,103]]),100,2,'ratchet')[1]=='stop'
    specs=[(s,y,m) for s in ASSETS for y in YEARS for m in (8,9)]
    with cf.ThreadPoolExecutor(max_workers=6) as ex: sources=dict(ex.map(download,specs))
    print('source status',Counter(v['status'] for v in sources.values()),flush=True)
    rows=[];cells={}
    for s in ASSETS:
        for y in YEARS:
            key=f'{s}/{y}'
            if any(sources[(s,y,m)]['status']!='verified' for m in (8,9)):cells[key]={'status':'unavailable'};continue
            try:
                rr=simulate(load(s,y),s,y);rows.extend(rr);cells[key]=stats(rr)
            except Exception as e:cells[key]={'status':'unavailable','reason':str(e)}
    r={'definition':'Panic proxy, not actual Omega limit orders or perpetuals. Hourly 24h loss at or below trailing 30d 10th percentile (preceding 720 hours), entry next hourly open, 24h fixed non-overlapping cohort; 14d average hourly range * 0.5 * sqrt(24) sets guide. Stop-first within ambiguous bars, gap stop at worse open, ratchet activated next 5m candle. Spot 1x, 20/100 bp flat round trip stress. No funding or live prices. September independent replication blocks fixed before results.','sources':{str(k):v for k,v in sources.items()},'cells':cells,'by_year':{str(y):stats([x for x in rows if x['year']==y]) for y in YEARS},'all':stats(rows),'rows':rows}
    (P/'proxy_replay_september.json').write_text(json.dumps(r,indent=2,allow_nan=False))
    print(json.dumps({'cells':{k:(v if 'status'in v else {z:round(q['net20_pct'],4) if q['net20_pct'] is not None else None for z,q in v.items()}) for k,v in cells.items()},'all':r['all'],'by_year':r['by_year']},indent=2),flush=True)
