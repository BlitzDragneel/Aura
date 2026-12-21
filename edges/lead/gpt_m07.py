"""python -m edges.lead.gpt_m07 PATH_TO_PINNED_MEMORY"""
import sys, json
from pathlib import Path
import numpy as np
import pandas as pd

STEP = pd.Timedelta(minutes=15)


def setup(past):
    mid = (past[:,1].max()+past[:,2].min())/2
    last = past[-1,3]
    four, one = past[-16,0], past[-4,0]
    if last>mid and last>four and last<one:
        sign, stop, trigger = 1, past[-4:,2].min(), past[-2,1]
    elif last<mid and last<four and last>one:
        sign, stop, trigger = -1, past[-4:,1].max(), past[-2,2]
    else:
        return None
    return dict(side=sign,mid=mid,open4h=four,open1h=one,close=last,
                trigger=trigger,stop=stop,confirmed=bool(sign*(last-trigger)>0))


def resolve(s, future):
    side, stop = s['side'], s['stop']
    entry = future[1,0]
    adverse, favorable = (2,1) if side==1 else (1,2)
    risk = side*(entry-stop)
    if side*(future[0,adverse]-stop)<=0 or risk<=0:
        return dict(status='cancel')
    target = entry+side*2*risk
    reason, fill = 'time', future[-1,3]
    for i,bar in enumerate(future[1:],1):
        if side*(bar[0]-stop)<=0:
            reason, fill = 'gap_stop', bar[0]
        elif side*(bar[0]-target)>=0:
            reason, fill = 'target', target
        elif side*(bar[adverse]-stop)<=0:
            reason, fill = 'stop', stop
        elif side*(bar[favorable]-target)>=0:
            reason, fill = 'target', target
        else:
            continue
        break
    pnl = side*(fill-entry)
    return dict(status='filled',entry=entry,target=target,exit=fill,reason=reason,
                exit_bar_offset=i, risk_bp=10000*risk/entry,
                r2=(pnl-.0002*entry)/risk,r5=(pnl-.0005*entry)/risk)


def summarize(rows):
    filled = [r for r in rows if r['status']=='filled']
    selected = [r for r in filled if r['confirmed']]
    def score(items):
        if not items:
            return dict(n=0,total=0)
        x=np.array([r['r2'] for r in items])
        curve=np.r_[0,x.cumsum()]
        return dict(n=len(items),days=len(set(r['h'][:10] for r in items)),
                    wins=int((x>0).sum()),total=x.sum(),mean2=x.mean(),
                    mean5=np.mean([r['r5'] for r in items]),
                    drawdown=(np.maximum.accumulate(curve)-curve).max())
    daily={}
    for r in filled:
        k=r['h'][:10]
        daily[k]=daily.get(k,0)+(0 if r['confirmed'] else -r['r2'])
    a=np.array(list(daily.values()))
    t=a.mean()*np.sqrt(len(a))/a.std(ddof=1) if len(a)>1 and a.std()>0 else None
    return dict(contexts=len(rows),cancelled=sum(r['status']=='cancel' for r in rows),
                incomplete=sum(r['status']=='incomplete' for r in rows),
                control=score(filled),confirmed=score(selected),daily_difference_t=t)


def replay(path,start="2026-11-16",end="2026-12-20",months=("2026-11","2026-12")):
    b=pd.read_csv(path)
    b.index=pd.to_datetime(b.t,utc=True)
    if not b.index.is_unique:
        raise ValueError('duplicate time')
    b=b[['o','h','l','c']]
    b=b[np.isfinite(b).all(axis=1)&(b>0).all(axis=1)&
        (b.h>=b[['o','c']].max(axis=1))&(b.l<=b[['o','c']].min(axis=1))]
    rows=[]
    missing=0
    busy=None
    for h in pd.date_range(start,end+' 23:00',tz='UTC',freq='h'):
        if h.hour>22 or (busy is not None and h<busy):
            continue
        past=b.reindex(pd.date_range(h-96*STEP,periods=96,freq=STEP)).to_numpy()
        if not np.isfinite(past).all():
            missing+=1
            continue
        s=setup(past)
        if s is None:
            continue
        busy=h+8*STEP
        future=b.reindex(pd.date_range(h,periods=8,freq=STEP)).to_numpy()
        outcome=resolve(s,future) if np.isfinite(future).all() else dict(status='incomplete')
        rows.append(dict(h=h.isoformat(),**s,**outcome))
    parts=[summarize([r for r in rows if r['h'].startswith(month)]) for month in months]
    full=summarize(rows)
    def good(period):
        x=period['confirmed']
        return x['n']>=20 and x['days']>=10 and min(x['mean2'],x['mean5'])>0 and x['total']>period['control']['total']
    passed=all(map(good,parts)) and (full['daily_difference_t'] or 0)>=2.5
    return dict(passed=bool(passed),missing_history=missing,periods=dict(zip(months,parts)),all=full,ledger=rows)


if __name__=='__main__':
    print(json.dumps({m:replay(Path(sys.argv[1])/(m+'_bars.csv')) for m in ('BTCUSD','XAUUSD','XAGUSD')},
                     allow_nan=False,indent=2))
