"""Paper-only frozen replication. No network or orders; no price data embedded.

Inputs: independently sourced regular-session exchange calendar CSV date,
split-adjusted closes CSV ticker,date,close, and exhaustive distributions
CSV ticker,ex_date,split_adjusted_cash. Both price and cash adjusted on
identical share basis. All data rights and provenance must be verified
outside this evaluator before scoring. Do not substitute NAV or midpoint.
"""
import argparse,csv,datetime as dt,math,statistics as st
from collections import defaultdict
from pathlib import Path
TICKERS=('LQD','MBB','TIP','MUB')
FIRST='2009-01'; LAST='2026-11'; COST=.0003

def evaluate(sessions, closes, distributions, first=FIRST,last=LAST,cost=COST):
    assert list(sessions)==sorted(set(sessions))
    assert all(dt.date.fromisoformat(x).isoformat()==x for x in sessions)
    months=defaultdict(list)
    for d in sessions:
        if first<=d[:7]<=last: months[d[:7]].append(d)
    dist=defaultdict(float)
    for symbol,ex,cash in distributions:
        if symbol not in TICKERS or not math.isfinite(cash) or cash<0: raise ValueError('bad distribution')
        if ex not in sessions: raise ValueError('ex-date not in calendar')
        dist[symbol,ex]+=cash
    rows=[]
    for month,days in sorted(months.items()):
        if len(days)<6: raise ValueError('incomplete month calendar '+month)
        entry,exit=days[-6],days[-1] # 5 subsequent sessions inclusive of exit
        row={'month':month,'entry_date':entry,'exit_date':exit}
        returns=[]
        for symbol in TICKERS:
            try: p0,p1=closes[symbol,entry],closes[symbol,exit]
            except KeyError as exc: raise ValueError('missing required close '+str(exc)) from exc
            if min(p0,p1)<=0 or not all(map(math.isfinite,(p0,p1))): raise ValueError('bad close')
            payout=sum(dist[symbol,d] for d in days if entry<d<=exit)
            ret=(p1+payout)/p0-1
            row[symbol+'_price_return']=p1/p0-1
            row[symbol+'_distribution_return']=payout/p0
            row[symbol+'_gross_return']=ret;returns.append(ret)
        row['equal_weight_net_return']=st.mean(returns)-cost
        rows.append(row)
    return rows

def summary(rows):
    x=[r['equal_weight_net_return'] for r in rows];n=len(x)
    mean=st.mean(x) if n else None
    return {'months':n,'mean':mean,'t':mean/(st.stdev(x)/math.sqrt(n)) if n>1 and st.stdev(x)>0 else None,
            'positive_months':sum(v>0 for v in x),'worst':min(x) if n else None}

def read(path):
    with open(path,newline='') as f:return list(csv.DictReader(f))

def main():
    p=argparse.ArgumentParser();p.add_argument('--sessions',required=True);p.add_argument('--closes',required=True);p.add_argument('--distributions',required=True);p.add_argument('--output',required=True);a=p.parse_args()
    import json
    sessions=[r['date'] for r in read(a.sessions)]
    closes={}
    for r in read(a.closes):
        k=(r['ticker'],r['date'])
        if k in closes:raise ValueError('duplicate close '+str(k))
        closes[k]=float(r['close'])
    distributions=[(r['ticker'],r['ex_date'],float(r['split_adjusted_cash'])) for r in read(a.distributions)]
    rows=evaluate(sessions,closes,distributions)
    if len(rows)!=215 or rows[0]['month']!=FIRST or rows[-1]['month']!=LAST:raise ValueError('not all 215 months')
    path=Path(a.output)
    if path.exists():raise FileExistsError(path)
    with path.open('x',newline='') as f:
        w=csv.DictWriter(f,fieldnames=list(rows[0]));w.writeheader();w.writerows(rows)
    print(json.dumps({'full':summary(rows),'2020_on':summary([r for r in rows if r['month']>='2020-01'])},indent=2))
if __name__=='__main__':main()
