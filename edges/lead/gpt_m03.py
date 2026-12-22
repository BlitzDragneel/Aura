"""M03 isolated paper ledger. Run after candle memory updates."""
import csv
import json
import math
import statistics
import sys
from datetime import date, datetime, timedelta, timezone
from pathlib import Path
from zoneinfo import ZoneInfo

NY = ZoneInfo("America/New_York")
START, SPLIT, END = date(2026, 12, 21), date(2027, 7, 1), date(2027, 12, 31)
CLOSED = set("2026-12-25 2027-01-01 2027-01-18 2027-02-15 2027-03-26 2027-05-31 "
             "2027-06-18 2027-07-05 2027-09-06 2027-11-25 2027-12-24".split())


def read_bars(path):
    bars = {}
    with path.open() as f:
        for row in csv.DictReader(f):
            t = datetime.fromisoformat(row["t"])
            if not t.tzinfo:
                raise ValueError("UTC offset missing")
            t = t.astimezone(NY)
            if not START <= t.date() <= END:
                continue
            try:
                values = [float(row[k]) for k in "ohlc"]
                o, h, low, c = values
                valid = all(math.isfinite(x) and x > 0 for x in values)
                valid &= low <= min(o, c) <= max(o, c) <= h
            except (ValueError, TypeError):
                valid = False
            bars[t] = values if valid and t not in bars else None
    return bars


def metrics(rows, field):
    net = [r[field] - 2 for _, r in rows]
    if not net:
        return {"n": 0}
    mean = statistics.mean(net)
    residual = {}
    for (day, _), x in zip(rows, net):
        w = date.fromisoformat(day).isocalendar()[:2]
        residual[w] = residual.get(w, 0) + x - mean
    k = len(residual)
    se = math.sqrt(k / (k-1) * sum(v*v for v in residual.values())) / len(net) if k > 1 else 0
    return dict(n=len(net), weeks=k, net2=mean, net5=mean-3, t=mean/se if se else None,
                wins2=sum(x > 0 for x in net)/len(net), trend2=-mean-4, random2=-2)


def summarize(records, now):
    output = {}
    for name, start, end in [('validation', START, SPLIT-timedelta(days=1)), ('final', SPLIT, END)]:
        rows = [(d,r) for d,r in records.items() if start <= date.fromisoformat(d) <= end]
        complete = [(d,r) for d,r in rows if r['status']=='settled']
        active = [(d,r) for d,r in complete if r['side']]
        coverage = len(complete)/len(rows) if rows else 0
        m = {key: metrics(active,key) for key in ('open_bp','post_lock_bp')}
        ok = now.date()>end and coverage>=.95 and all(
            s['n']>=25 and s['weeks']>=12 and s['net5']>0 and
            s['net2']>max(s['trend2'],s['random2']) and
            (name!='final' or (s['t'] is not None and s['t']>=2)) for s in m.values())
        output[name] = dict(sessions=len(rows), coverage=coverage, passed=ok, **m)
    return output


def run(state, now=None):
    now = (now or datetime.now(timezone.utc)).astimezone(NY)
    root = Path(state)/'memory'
    path = root/'GPT_M03.json'
    records = json.loads(path.read_text())['sessions'] if path.exists() else {}
    bars = read_bars(root/'NAS100_bars.csv')
    stamp = now.isoformat()
    for i in range((min(now.date(),END)-START).days+1):
        day = START + timedelta(days=i)
        key = day.isoformat()
        if day.weekday()>=5 or key in CLOSED:
            continue
        times = [datetime(day.year,day.month,day.day,9,30,tzinfo=NY)+timedelta(minutes=15*j)
                 for j in range(9)]
        if now < times[4]:
            continue
        first = [bars.get(t) for t in times[:4]]
        if key not in records:
            if now >= times[6]:
                records[key] = dict(status='missed', seen=stamp)
                continue
            if not all(first):
                continue
            high = max(first[0][1], first[1][1])
            low = min(first[0][2], first[1][2])
            side = -1 if min(first[2][3],first[3][3])>high else (
                1 if max(first[2][3],first[3][3])<low else 0)
            records[key] = dict(status='locked', side=side, inputs=first, locked=stamp)
        r = records[key]
        # Feed fix 2026-12-22 (not a rule change): Yahoo futures arrive 10 minutes late, so the 11:30 bar cannot exist at
        # 11:45. A session flagged only because that bar was not there yet returns to its original, untouched lock.
        if (r['status']=='quarantined' and r.get('reason')=='missing or revised outcome bars' and 'tail' not in r
                and now <= times[-1]+timedelta(hours=24)       # Astra, 22 Dec: late data has a cutoff, after it the session stays out
                and all(bars.get(t) for t in times)
                and all(p is None or p==bars.get(t) for p,t in zip(r.get('partial_tail',[]),times[4:]))):
            r.update(status='locked', reopened=stamp, first_flagged=r.pop('flagged'))
            r.pop('reason')
        if r['status'] not in ('locked','settled'):
            continue
        if first != r['inputs']:
            r.update(status='quarantined', reason='decision bars changed', flagged=stamp)
            continue
        if now < times[-1]+timedelta(minutes=15):
            continue
        tail = [bars.get(t) for t in times[4:]]
        if not all(tail) and now < times[-1]+timedelta(minutes=60):
            continue                       # still inside the feed's delay: wait, do not judge
        if not all(tail) or ('tail' in r and tail!=r['tail']):
            r.update(status='quarantined',reason='missing or revised outcome bars',flagged=stamp,partial_tail=tail)
        elif r['status']=='locked':
            r.update(status='settled', tail=tail, settled=stamp)
            if r['side']:
                for j,field in [(0,'open_bp'),(2,'post_lock_bp')]:
                    r[field] = r['side']*(tail[4][0]/tail[j][0]-1)*10000
    report = summarize(records,now)
    out = dict(mode='paper only', sessions=records, summary=report,
               review_eligible=all(x['passed'] for x in report.values()))
    tmp = path.with_suffix('.tmp')
    tmp.write_text(json.dumps(out, indent=2, allow_nan=False)+'\n')
    tmp.replace(path)
    return out


if __name__=='__main__':
    run(sys.argv[1])
