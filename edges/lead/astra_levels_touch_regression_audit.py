"""Synthetic-only regression evidence for the paper level touch display.
Run from the pinned Aura checkout with PYTHONPATH=. python /path/to/this.py.
No real trades, data downloads, production state, or strategy scoring.
"""
import tempfile
from pathlib import Path
import pandas as pd
from edges.alerts import levels as V
from edges.alerts import plans

def stamp(x): return pd.Timestamp('2026-01-02 '+x, tz='UTC')
def bars(times, highs, lows):
    return pd.DataFrame({'h': highs, 'l': lows, 'c': 100.}, index=pd.DatetimeIndex([stamp(x) for x in times], tz='UTC'))
def trade(**kw):
    base=dict(id='a', rule='synthetic', market='TEST', sym='TESTUSDT',
              side='long', entry=100., stop=98., stop_far=False, target=106.,
              opened=stamp('14:55').isoformat(), due=stamp('16:00').isoformat(),
              closed=stamp('15:02').isoformat(), result=0., why='time')
    return dict(base, **kw)
def run(t, b, now='15:20'):
    with tempfile.TemporaryDirectory() as tmp:
        return V.update(Path(tmp), [], [t], stamp(now), lambda *_: b, new={'a'})['a']

# 1. A candle ending after the actual closure may contain a later price touch.
r=run(trade(), bars(['14:55','15:00','15:05'], [101,103,110], [99,99,90]))
assert r['complete'] and r['order']==['tp1'] and r['touched']['tp1']==stamp('15:00').isoformat()
print('1: TP1 reported from 15:00–15:05 candle, despite closure 15:02; actual pre-close order UNKNOWN')

# 2. Missing middle bar silently advances seen and marks the record complete.
t=trade(closed=stamp('15:15').isoformat())
with tempfile.TemporaryDirectory() as tmp:
    p=Path(tmp)
    b=bars(['14:55','15:00','15:10'], [101,101,101], [99,99,99])
    r=V.update(p, [], [t], stamp('15:20'), lambda *_: b, new={'a'})['a']
    assert r['complete'] and r['seen']==stamp('15:15').isoformat()
    assert V.reached(r)=='On the way it touched none of the levels.'
    recovered=bars(['14:55','15:00','15:05','15:10'], [101,101,103,101], [99]*4)
    r2=V.update(p, [], [t], stamp('15:25'), lambda *_: recovered)['a']
    assert r2['order']==[] and r2==r
print('2: missing 15:05 bar causes false complete/none; later available TP1 bar never revisited')

# 3. Empty successful provider response is finalised as no touches rather than unknown.
r=run(trade(),bars([],[],[]))
assert r['complete'] and not r.get('no_prices') and V.reached(r)=='On the way it touched none of the levels.'
print('3: zero bars treated as complete and none touched')

# 4. Hourly fallback ambiguity mislabeled as 5 minutes.
row=dict(levels=V.make(trade(), None), seen=stamp('15:00').isoformat(), bar='1h', best=0., worst=0., touched={}, order=[], complete=True)
r=V.walk(row,bars(['15:00'],[103],[97]),stamp('16:00'))
assert r['unclear'] and 'within 5 minutes' in V.reached(r)
print('4: 1h bar ambiguous touch reported as within 5 minutes')

# 5. A guide stop is called the stop loss even though it is not the rule exit.
t=trade(stop=50., stop_far=True, target=None)
L=V.make(t,.04)
row=dict(levels=L, seen=stamp('15:00').isoformat(),bar='5min',best=0.,worst=0.,touched={},order=[],complete=True)
r=V.walk(row,bars(['15:00'],[101],[97]),stamp('15:05'))
assert r['order']==['stop'] and L['stop']==98 and L['emergency']==50
assert V.reached(r)=='On the way it touched the stop loss.'
print('5: guide touch reported as the stop loss, although emergency exit is 50; label should say guide')
print('All five synthetic defect reproductions passed.')
