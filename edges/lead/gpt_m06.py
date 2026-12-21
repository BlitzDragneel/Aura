"""Run python -m edges.lead.gpt_m06 PATH_TO_MEMORY on the registered snapshot."""
import json
import sys
from pathlib import Path
import pandas as pd
import numpy as np

MIN = pd.Timedelta(minutes=1)
START, SPLIT, END = [pd.Timestamp(s, tz='UTC') for s in ('2026-11-18','2026-12-01','2026-12-21')]


def stats(frame, side):
    d = frame.loc[frame[side]!=0]
    if d.empty:
        return dict(n=0)
    gross = d[side]*d.ret
    net = gross-2
    residual = (net-net.mean()).groupby(d.index.normalize()).sum()
    k = len(residual)
    se = np.sqrt(k/(k-1)*residual.pow(2).sum())/len(d) if k>1 else 0
    return dict(n=len(d),days=k,wins=int((net>0).sum()),gross=float(gross.mean()),
                net2=float(net.mean()),net5=float(net.mean()-3),long2=float(d.ret.mean()-2),
                t=float(net.mean()/se) if se else None)


def timing(df):
    return dict(records=len(df),early=int((df.delay<15).sum()),
                late=int((df.delay>=30).sum()),on_time=int(((df.delay>=15)&(df.delay<30)).sum()))


def evaluate(p,b):
    p=p[(p.bar>=START)&(p.bar<END)].sort_values('utc',kind='stable')
    if p.utc.isna().any():
        raise ValueError('bad issuance time')
    duplicates=int(p.bar.duplicated().sum())
    p=p.drop_duplicates('bar').set_index('bar')
    p['delay']=(p.utc-p.index)/MIN
    audit=dict(all=timing(p),duplicates=duplicates)
    f=p[p.index.minute==0].copy()
    audit['hourly']=timing(f)
    f=f[(f.delay>=15)&(f.delay<30)].copy()
    b=b.loc[~b.index.duplicated(keep=False),['o','h','l','c']]
    b=b[np.isfinite(b).all(axis=1)&(b>0).all(axis=1)&
        (b.h>=b[['o','c']].max(axis=1))&(b.l<=b[['o','c']].min(axis=1))]
    ok=np.logical_and.reduce([(f.index+i*MIN).isin(b.index) for i in (0,15,30,45,60)])
    audit['missing_bars']=int((~ok).sum())
    f=f.loc[ok].copy()
    prob=f[['p_up1h','p_up4h']]
    if not ((prob>=0)&(prob<=1)).all().all():
        raise ValueError('missing probability')
    f['ret']=10000*(b.c.reindex(f.index+60*MIN).to_numpy()/b.o.reindex(f.index+30*MIN).to_numpy()-1)
    f['base']=np.sign(f.p_up1h-.5)
    f['agreement']=np.select([(f.p_up1h>=.55)&(f.p_up4h>.5),
                              (f.p_up1h<=.45)&(f.p_up4h<.5)],[1,-1],default=0)
    f['existing']=f.call.map({'UP':1,'DOWN':-1,'no call':0})
    if f.existing.isna().any():
        raise ValueError('unexpected call label')
    result={}
    for name,d in [('nov',f[f.index<SPLIT]),('dec',f[f.index>=SPLIT]),('combined',f)]:
        result[name]={key:stats(d,key) for key in ('base','agreement','existing')}
    passed=(result['combined']['agreement'].get('t') or 0)>=2.5
    for period in ('nov','dec'):
        s=result[period]['agreement']
        passed=passed and s['n']>=30 and s['days']>=8 and s['net5']>0 and s['net2']>max(s['long2'],result[period]['base']['net2'])
    return dict(audit=audit,summary=result,passed=passed)


def main(root):
    p=pd.read_csv(root/'predictions.csv')
    for k in ['bar','utc']:
        p[k]=pd.to_datetime(p[k],utc=True)
    out={}
    for symbol in ['BTCUSD','XAUUSD','XAGUSD']:
        b=pd.read_csv(root/(symbol+'_bars.csv'))
        b.index=pd.to_datetime(b.t,utc=True)
        out[symbol]=evaluate(p[p.market==symbol],b)
    return out


if __name__=='__main__':
    print(json.dumps(main(Path(sys.argv[1])),indent=2,allow_nan=False))
