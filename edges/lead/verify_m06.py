"""Independent check of M06 with the standard library. Run on pinned memory directory."""
import csv
import json
import sys
from datetime import datetime, timedelta, timezone
from pathlib import Path
from statistics import mean


def verify(root, report):
    start = datetime(2026,11,18,tzinfo=timezone.utc)
    step = timedelta(minutes=15)
    with (root/'predictions.csv').open() as f:
        rows = list(csv.DictReader(f))
    for symbol, result in report.items():
        with (root/(symbol+'_bars.csv')).open() as f:
            bars = {datetime.fromisoformat(x['t']):x for x in csv.DictReader(f)}
        pred = {datetime.fromisoformat(x['bar']):x for x in rows if x['market']==symbol}
        marks = []
        misses = []
        for i in range(33*96):
            t = start+i*step
            if t not in pred:
                misses.append(t.isoformat())
                continue
            r=pred[t]
            issued = datetime.fromisoformat(r['utc']).replace(tzinfo=timezone.utc)
            assert t+step <= issued < t+2*step
            if t.minute:
                continue
            p,q=float(r['p_up1h']),float(r['p_up4h'])
            side=1 if p>=.55 and q>.5 else -1 if p<=.45 and q<.5 else 0
            entry=float(bars[t+2*step]['o'])
            exit_price=float(bars[t+4*step]['c'])
            if side:
                marks.append(side*10000*(exit_price-entry)/entry-2)
        s=result['summary']['combined']['agreement']
        assert len(marks)==s['n'] and sum(x>0 for x in marks)==s['wins']
        assert abs(mean(marks)-s['net2'])<1e-8
        print(symbol,len(marks),mean(marks),misses)


if __name__=='__main__':
    verify(Path(sys.argv[1]),json.loads(Path(sys.argv[2]).read_text()))
