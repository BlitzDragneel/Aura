"""FLOW-STRENGTH-01. Frozen long-only spot proxy, new calendar blocks May/July 2022–26. No live orders."""
import concurrent.futures as cf,json,pathlib,zipfile
from collections import Counter
import numpy as np
import pandas as pd
from replay import download,one_path
from break_even_replay import be_path
from entry_compare import summary
P=pathlib.Path(__file__).parent
ASSETS=('BTCUSDT','ETHUSDT','SOLUSDT');YEARS=(2022,2023,2024,2025,2026);MONTHS=(5,7)
RULES=('volume_breakout','capitulation_reclaim','relative_leader','relative_laggard_reclaim','daily_control')
def load_flow(sym,year,month):
    chunks=[]
    for m in (month-1,month):
        with zipfile.ZipFile(P/f'{sym}-5m-{year}-{m:02d}.zip') as z:
            f=pd.read_csv(z.open(z.namelist()[0]),header=None,usecols=[0,1,2,3,4,7,10],names=['ts','o','h','l','c','qv','taker_buy_qv'])
        t=f.ts.astype('int64');f.index=pd.to_datetime(t,unit='us' if t.iloc[0]>10**14 else 'ms',utc=True);chunks.append(f.drop(columns='ts'))
    d=pd.concat(chunks);want=pd.date_range(f'{year}-{month-1:02d}-01',f'{year}-{month+1:02d}-01',freq='5min',inclusive='left',tz='UTC')
    if not d.index.equals(want):raise ValueError(f'missing {len(want.difference(d.index))}; extra {len(d.index.difference(want))}; duplicate {d.index.duplicated().sum()}')
    if not (np.isfinite(d.values).all() and (d[['o','h','l','c']].values>0).all() and ((d.l<=d[['o','c']].min(axis=1))&(d.h>=d[['o','c']].max(axis=1))).all() and (d.qv>=0).all() and (d.taker_buy_qv>=0).all() and (d.taker_buy_qv<=d.qv+1e-6).all()):
        raise ValueError('OHLC/quote volume/taker volume validation')
    return d
def hourly(d):
    h=d.resample('1h').agg({'o':'first','h':'max','l':'min','c':'last','qv':'sum','taker_buy_qv':'sum'})
    return h
def signals(h,rr,sym):
    c=h.c; r1=c/c.shift(1)-1; r24=rr[sym]; qbase=h.qv.shift(1).rolling(48).median();imb=2*h.taker_buy_qv/h.qv.replace(0,np.nan)-1
    vol=(qbase>0)&(h.qv>=2*qbase)
    h24=h.h.shift(1).rolling(24).max();h6=h.h.shift(1).rolling(6).max()
    absmed=r1.abs().shift(1).rolling(48).median()
    capit=(r1<=-2*absmed)&(r1<0)&vol&(imb<=-.1)
    broad=rr.median(axis=1);rankmax=rr.max(axis=1);rankmin=rr.min(axis=1)
    s=pd.DataFrame({'volume_breakout':(c>h24)&vol&(imb>=.1),
       'capitulation_reclaim':capit.shift(1,fill_value=False)&(c>h.h.shift(1))&(imb>=0),
       'relative_leader':(r24==rankmax)&(r24>0)&(broad>0)&(c>h6),
       'relative_laggard_reclaim':(r24.shift(1)==rankmin.shift(1))&(r24.shift(1)<0)&(broad.shift(1)<0)&(c>h.h.shift(1))&vol&(imb>=.1),
       'daily_control':h.index.hour==23},index=h.index)
    sf=((h.h-h.l)/c).rolling(336,min_periods=336).mean()*.5*np.sqrt(24)
    return s,sf
def simulate(d,hh,rr,sym,year,month):
    h=hh[sym];sig,sf=signals(h,rr,sym);out=[]
    start=pd.Timestamp(f'{year}-{month:02d}-01',tz='UTC');end=pd.Timestamp(f'{year}-{month+1:02d}-01',tz='UTC')
    for rule in RULES:
        next_ok=start
        for t in h.index[sig[rule]]:
            t0=t+pd.Timedelta(hours=1);due=t0+pd.Timedelta(hours=24)
            if t0<next_ok or due>end or not (0<sf[t]<.5):continue
            a=d.loc[t0:due-pd.Timedelta(minutes=5),['o','h','l','c']].values
            if len(a)!=288:raise ValueError('path gap')
            e=a[0][0];step=e*sf[t];next_ok=due
            be=be_path(a,e,step,'be_ladder');base=dict(zip(('gross','reason','armed'),one_path(a,e,step,'time')))
            out.append({'sym':sym,'year':year,'month':month,'rule':rule,'entry_time':t0.isoformat(),'risk_pct':float(step/e*100),'be':be,'time':base})
    return out
def fixtures():
    idx=pd.date_range('2022-01-01',periods=800,freq='1h',tz='UTC')
    h=pd.DataFrame({'o':100.,'h':100.1,'l':99.9,'c':100.,'qv':1000.,'taker_buy_qv':500.},index=idx)
    rr=pd.DataFrame(0.,index=idx,columns=ASSETS)
    a,s=signals(h,rr,ASSETS[0]);assert not a[list(RULES[:-1])].any().any()
    h.loc[idx[-1],['h','c','qv','taker_buy_qv']]=[105.,105.,3000.,2000.]
    rr.loc[idx[-1],:]=[.05,.02,.03]
    b,s2=signals(h,rr,ASSETS[0])
    assert b.volume_breakout.iloc[-1] and b.relative_leader.iloc[-1]
    assert a.iloc[:-1].equals(b.iloc[:-1]);assert s.iloc[:-1].equals(s2.iloc[:-1])
    print('4 causality/control checks passed',flush=True)
if __name__=='__main__':
    fixtures()
    specs=[(s,y,m) for s in ASSETS for y in YEARS for block in MONTHS for m in (block-1,block)]
    with cf.ThreadPoolExecutor(max_workers=6) as ex:sources=dict(ex.map(download,specs))
    print('archive status',Counter(v['status'] for v in sources.values()),flush=True)
    rows=[];excluded={}
    for y in YEARS:
        for m in MONTHS:
            if any(sources[(s,y,j)]['status']!='verified' for s in ASSETS for j in (m-1,m)):excluded[f'{y}-{m:02d}']='incomplete common universe archives';continue
            try:
                data={s:load_flow(s,y,m) for s in ASSETS};hh={s:hourly(data[s]) for s in ASSETS}
                c=pd.DataFrame({s:hh[s].c for s in ASSETS});rr=c/c.shift(24)-1
                block=[]
                for s in ASSETS:block.extend(simulate(data[s],hh,rr,s,y,m))
                rows.extend(block)
            except Exception as exc:excluded[f'{y}-{m:02d}']=str(exc)
    results={}
    for k in RULES:
        x=[r for r in rows if r['rule']==k];early=summary([r for r in x if r['year']<=2024],True);held=summary([r for r in x if r['year']>=2025],True)
        gates={'candidate':k!='daily_control','held_n_ge50':held['n']>=50,'held_dates_ge30':held['dates']>=30,'both_positive':early['n']>0 and held['n']>0 and early['net20_pct']>0 and held['net20_pct']>0,'held_cost_stress_positive':held['n']>0 and held['net100_pct']>0,'held_lower99_positive':held.get('date_bootstrap_99_pct',[0])[0]>0}
        results[k]={'all':summary(x,True),'discovery_2022_24':early,'held_2025_26':held,'year':{str(y):summary([r for r in x if r['year']==y]) for y in YEARS},'gates':gates,'passes':all(gates.values())}
    r={'definition':'Frozen May/July 2022–26, previous month warmup, BTC ETH SOL common universe complete. Binance quote volume & taker buy quote volume. Same fixed BE ladder and entry embargo from ENTRY-FAMILY-01. Discovery22-24 held25-26 within experiment. Five-family conservative date 99% bootstrap reused. No tuning, paper spot proxy only.','sources':{str(k):v for k,v in sources.items()},'excluded':excluded,'results':results,'rows':rows}
    (P/'flow_strength.json').write_text(json.dumps(r,indent=2,allow_nan=False)+'\n')
    print(json.dumps({'excluded':excluded,'results':{k:{j:v[j] for j in ('all','discovery_2022_24','held_2025_26','passes')} for k,v in results.items()}},indent=2),flush=True)
