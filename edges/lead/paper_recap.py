"""Paper recap by local signal-bar close. Run with paths to signals.json and XAUUSD_bars.csv."""
import json, sys, csv
from datetime import datetime,timezone
from zoneinfo import ZoneInfo

NY=ZoneInfo("America/Port_of_Spain")
STEP=900000


def follow(x,bars,delay=1):
    t=x['logged_ms']
    d=1 if x['side']=='buy' else -1
    stop=x['stop']
    if t not in bars or t+STEP not in bars:
        return 'missing'
    adverse,favourable=(2,1) if d==1 else (1,2)
    price=bars[t+STEP][0] if delay else x['fill']
    if (delay and d*(bars[t][adverse]-stop)<=0) or d*(price-stop)<=0:
        return 'invalid'
    goal=price+2*(price-stop)
    for i in range(delay,96+delay):
        a=bars.get(t+i*STEP)
        if not a:
            return 'missing'
        if d*(a[adverse]-stop)<=0:
            return 'stop'
        if d*(a[favourable]-goal)>=0:
            return '2R'
    return 'time'


def recap(signals, bars, start='2026-12-13', end='2026-12-18'):
    out={}
    for symbol in ('XAUUSD','NAS100','US30'):
        items=[]
        for x in signals:
            t=datetime.fromtimestamp(x['logged_ms']/1000,timezone.utc).astimezone(NY).isoformat()
            if x['symbol']!=symbol or not start<=t[:10]<=end or not x.get('sent'):
                continue
            net=x.get('R_ladder') if x.get('status')=='closed' else None
            items.append(dict(id=x['id'],local=t,side=x['side'],plan=x.get('plan_sent'),
                              net=net,reason=x.get('outcome'),end=x.get('closed_ms'),
                              same_fill=follow(x,bars,0) if symbol=='XAUUSD' else None,
                              check=follow(x,bars) if symbol=='XAUUSD' else None))
        closed=[x for x in items if x['net'] is not None]
        gains=[x['net'] for x in closed if x['net']>0]
        losses=[x['net'] for x in closed if x['net']<0]
        out[symbol]=dict(flagged=len(items),unique_times=len(set(x['local'] for x in items)),
                         plans=sum(bool(x['plan']) for x in items),closed=len(closed),
                         positive=len(gains),negative=len(losses),win_sum=sum(gains),
                         loss_sum=sum(losses),net=sum(gains)+sum(losses),rows=items)
    return out


if __name__=='__main__':
    with open(sys.argv[2]) as f:
        bars={round(datetime.fromisoformat(x['t']).timestamp()*1000):
              [float(x[k]) for k in 'ohlc'] for x in csv.DictReader(f)}
    with open(sys.argv[1]) as f:
        print(json.dumps(recap(json.load(f)['signals'],bars,*sys.argv[3:]),indent=2))
