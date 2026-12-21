"""python -m edges.lead.gpt_m08 b08.csv f08.csv"""
import sys,json
import pandas as pd
from .gpt_m07 import replay,summarize


def audit(bars,rates):
    ticks=pd.to_datetime(pd.read_csv(bars).t,utc=True)
    expected=pd.date_range('2024-12-31',periods=35136,freq='15min',tz='UTC')
    if not expected.equals(pd.DatetimeIndex(ticks)):
        raise ValueError('non-contiguous BTC bars')
    f=pd.read_csv(rates)
    f.index=pd.to_datetime(f.ms,unit='ms',utc=True).dt.round('h')
    if not f.index.equals(pd.date_range('2025-01-01',periods=1095,freq='8h',tz='UTC')):
        raise ValueError('funding timestamps')
    if not (f.mark>0).all() or f.rate.isna().any():
        raise ValueError('invalid funding data')
    months=[f'2025-{m:02}' for m in range(1,13)]
    raw=replay(bars,'2025-01-01','2025-12-31',months)
    rows=raw['ledger']
    if raw['missing_history'] or raw['all']['incomplete']:
        raise ValueError('incomplete replay')
    for r in rows:
        if r['status']!='filled':
            continue
        h=pd.Timestamp(r['h'])
        entry=h+pd.Timedelta(minutes=15)
        end=h+pd.Timedelta(minutes=15*(r['exit_bar_offset']+1))
        event=f[(f.index>=entry)&(f.index<end)]
        r['funded']=bool(len(event))
        r['funding_r']=float(-r['side']*(event.rate*event.mark).sum()/abs(r['entry']-r['stop']))
    def report(part):
        s=summarize(part)
        a=[r for r in part if r['confirmed'] and r['status']=='filled']
        s['funded']=sum(r['funded'] for r in a)
        s['after_funding']={str(k):sum(r['r2']-(k-2)/r['risk_bp']+r['funding_r'] for r in a)
                            for k in [2,5,10,20]}
        return s
    halves=[report([r for r in rows if (r['h']<'2025-07')==first]) for first in (True,False)]
    total=report(rows)
    def good(s):
        a=s['confirmed']
        return a['n']>=20 and a['days']>=10 and min(a['mean2'],a['mean5'])>0 and a['total']>s['control']['total']
    passed=all(map(good,halves)) and (total['daily_difference_t'] or 0)>=2.5
    return dict(passed=bool(passed),year=total,halves=halves,
                months={m:report([r for r in rows if r['h'].startswith(m)]) for m in months},
                trades=[r for r in rows if r['status']=='filled' and r['confirmed']])


if __name__=='__main__':
    print(json.dumps(audit(*sys.argv[1:]),indent=2,allow_nan=False))
