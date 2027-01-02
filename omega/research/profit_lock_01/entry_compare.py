"""ENTRY-FAMILY-01: fixed break-even ladder and five entry hypotheses, paper-only spot proxy."""
import concurrent.futures as cf, json, pathlib
from collections import Counter, defaultdict
import numpy as np
import pandas as pd
from replay import download, one_path
from break_even_replay import be_path,load
P=pathlib.Path(__file__).parent
ASSETS=('BTCUSDT','ETHUSDT','SOLUSDT');YEARS=(2022,2023,2024,2025,2026);MONTHS=(6,10)
RULES=('panic','trend_pullback','donchian24','compression','rsi_recovery','daily_control')
def indicators(h):
    c=h.c; e20=c.ewm(span=20,adjust=False,min_periods=20).mean();e50=c.ewm(span=50,adjust=False,min_periods=50).mean();e200=c.ewm(span=200,adjust=False,min_periods=200).mean()
    r=c/c.shift(24)-1;q=r.shift(1).rolling(720,min_periods=720).quantile(.1)
    hi24=h.h.shift(1).rolling(24).max()
    hi6=h.h.shift(1).rolling(6).max()
    rng6=(hi6-h.l.shift(1).rolling(6).min())/c.shift(1)
    range_low=rng6.shift(1).rolling(168,min_periods=168).quantile(.25)
    d=c.diff();g=d.clip(lower=0).ewm(alpha=1/14,adjust=False,min_periods=14).mean();l=(-d.clip(upper=0)).ewm(alpha=1/14,adjust=False,min_periods=14).mean()
    rsi=100-100/(1+g/l)
    return pd.DataFrame({'panic':(r<=q)&(r<0),'trend_pullback':(e50>e200)&(c>e20)&(c.shift(1)<=e20.shift(1)),
      'donchian24':c>hi24,'compression':(rng6<=range_low)&(c>hi6),'rsi_recovery':(rsi>30)&(rsi.shift(1)<=30),
      'daily_control':(h.index.hour==23)},index=h.index), ((h.h-h.l)/h.c).rolling(336,min_periods=336).mean()*.5*np.sqrt(24)
def simulate(d,sym,year,month):
    h=d.resample('1h').agg({'o':'first','h':'max','l':'min','c':'last'})
    sig,sf=indicators(h);out=[];start=pd.Timestamp(f'{year}-{month:02d}-01',tz='UTC');end=pd.Timestamp(f'{year}-{month+1:02d}-01',tz='UTC')
    for rule in RULES:
        next_ok=start
        for t in h.index[sig[rule]]:
            t0=t+pd.Timedelta(hours=1);due=t0+pd.Timedelta(hours=24)
            if t0<next_ok or due>end or not (0<sf[t]<.5):continue
            a=d.loc[t0:due-pd.Timedelta(minutes=5)].values
            if len(a)!=288:raise ValueError('incomplete path')
            e=a[0][0];risk=e*sf[t];next_ok=due
            be=be_path(a,e,risk,'be_ladder');base=dict(zip(('gross','reason','armed'),one_path(a,e,risk,'time')))
            out.append({'sym':sym,'year':year,'month':month,'rule':rule,'entry_time':t0.isoformat(),'risk_pct':float(risk/e*100),'be':be,'time':base})
    return out
def summary(rows,bootstrap=False):
    v=np.array([100*x['be']['gross']-.2 for x in rows]);w=np.array([100*x['time']['gross']-.2 for x in rows])
    days=defaultdict(list)
    for r in rows:days[r['entry_time'][:10]].append(100*r['be']['gross']-.2)
    o={'n':len(v),'dates':len(days),'net20_pct':float(v.mean()) if len(v) else None,'net100_pct':float(v.mean()-.8) if len(v) else None,'time_net20_pct':float(w.mean()) if len(w) else None,'wins':int(sum(v>1e-6)),'flat':int(sum(abs(v)<=1e-6)),'worst_net_pct':float(v.min()) if len(v) else None,'tp2':sum(x['be']['reached']>=2 for x in rows),'tp3':sum(x['be']['reached']>=3 for x in rows)}
    if bootstrap and len(days)>1:
        g=np.array([(len(q),sum(q)) for q in days.values()]);rng=np.random.default_rng(20270102);i=rng.integers(len(g),size=(10000,len(g)));boot=g[i,1].sum(axis=1)/g[i,0].sum(axis=1)
        # Five candidate families: 99% central interval, descriptive date block bootstrap.
        o['date_bootstrap_99_pct']=np.quantile(boot,[.005,.995]).tolist()
    return o
def fixtures():
    idx=pd.date_range('2022-01-01',periods=800,freq='1h',tz='UTC')
    h=pd.DataFrame({'o':100.,'h':100.1,'l':99.9,'c':100.},index=idx)
    a,s=indicators(h);assert not a[['panic','trend_pullback','donchian24','compression','rsi_recovery']].any().any()
    assert a.daily_control.sum()==33
    h.loc[idx[-1],['h','c']]=[105,105];a2,s2=indicators(h)
    assert a2.donchian24.iloc[-1] and a2.iloc[:-1].equals(a.iloc[:-1])
    assert s.iloc[:-1].equals(s2.iloc[:-1])
    print('4 causality/control checks passed',flush=True)
if __name__=='__main__':
    fixtures()
    specs=[(s,y,m) for s in ASSETS for y in YEARS for block in MONTHS for m in (block-1,block)]
    with cf.ThreadPoolExecutor(max_workers=6) as ex:sources=dict(ex.map(download,specs))
    print('archive status',Counter(v['status'] for v in sources.values()),flush=True)
    rows=[];excluded={}
    for s in ASSETS:
        for y in YEARS:
            for m in MONTHS:
                key=f'{s}/{y}-{m:02d}'
                if any(sources[(s,y,j)]['status']!='verified' for j in (m-1,m)):excluded[key]='archive acquisition/checksum';continue
                try:rows.extend(simulate(load(s,y,m),s,y,m))
                except Exception as ex:excluded[key]=str(ex)
    results={}
    for k in RULES:
        x=[r for r in rows if r['rule']==k];early=summary([r for r in x if r['year']<=2024],True);held=summary([r for r in x if r['year']>=2025],True);all_=summary(x,True)
        gates={'candidate':k!='daily_control','held_n_ge50':held['n']>=50,'held_dates_ge30':held['dates']>=30,'both_positive':early['n']>0 and held['n']>0 and early['net20_pct']>0 and held['net20_pct']>0,'held_cost_stress_positive':held['n']>0 and held['net100_pct']>0,'held_lower99_positive':held.get('date_bootstrap_99_pct',[0])[0]>0}
        results[k]={'all':all_,'discovery_2022_24':early,'held_2025_26':held,'year':{str(y):summary([r for r in x if r['year']==y]) for y in YEARS},'gates':gates,'passes':all(gates.values())}
    report={'definition':'Five frozen long-only hourly entry rules + daily-open control. June/October 2022-26, prior month warmup, no overlap <=24h per symbol within rule, next bar entry, same fixed BE ladder from PROFIT-LOCK-02 and time benchmark, spot 1x, cost20/100bp. Discovery2022-24, held2025-26. No optimization or retune. Five-candidate 99% central date-block bootstrap diagnostic. Require both positive, held >=50 on >=30 dates, lower99>0 and held net100>0. Not execution or perpetual evidence.','sources':{str(k):v for k,v in sources.items()},'excluded':excluded,'results':results,'rows':rows}
    (P/'entry_compare.json').write_text(json.dumps(report,indent=2,allow_nan=False)+'\n')
    print(json.dumps({'excluded':excluded,'results':{k:{j:v[j] for j in ('all','discovery_2022_24','held_2025_26','gates','passes')} for k,v in results.items()}},indent=2),flush=True)
