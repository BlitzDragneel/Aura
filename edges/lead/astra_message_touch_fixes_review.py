"""Independent synthetic review of exact b2f56910f6e41c5f403fb7def480fe7e2d34f37a, display only. No network or production writes."""
import importlib.util, sys, types, tempfile
from pathlib import Path
import pandas as pd
for n in ['edges','edges.alerts','edges.alerts.plans']:
    sys.modules[n]=types.ModuleType(n)
sys.modules['edges.alerts.plans'].px=lambda x:f'{x:.2f}'
s=importlib.util.spec_from_file_location('review_levels',Path(__file__).with_name('levels.py'))
v=importlib.util.module_from_spec(s);s.loader.exec_module(v)
def ts(t):return pd.Timestamp('2026-12-24 '+t,tz='UTC')
def frame(times,highs,low=99):
 return pd.DataFrame({'h':highs,'l':low,'c':100.},index=pd.DatetimeIndex([ts(t) for t in times],tz='UTC'))
def trade(**kw):
 return dict(dict(id='a',rule='x',market='SOL',sym='SOLUSDT',side='long',entry=100.,stop=98.,target=106.,stop_far=False,opened=ts('15:00').isoformat(),closed=ts('15:20').isoformat(),due=ts('18:00').isoformat(),result=0.,why='time',plan=None),**kw)
def update(t,b,now='15:36'):
 with tempfile.TemporaryDirectory() as p:
  return v.update(p,[],[t],ts(now),lambda *_:b,new={'a'})['a']
# Original fixes: post-close full candle no touch, missing crypto candle waits, guide stop named; no prices fail closed.
t=trade(closed=ts('15:12').isoformat())
r=update(t,frame(['15:00','15:05','15:10','15:15'],[101,101,105,110]))
assert r['complete'] and not r['order']
assert v.reached(r)=='On the way it touched none of the levels.'
print('PASS post-close candle excluded; residual partial exit interval not described as unknown:',v.reached(r))
r=update(trade(),frame(['15:00','15:05','15:15'],[101,101,101]))
assert not r.get('complete') and v.reached(r) is None
print('PASS crypto interior missing candle waits')
r=update(trade(),frame([],[]))
assert v.reached(r) is None
print('PASS empty crypto bars unknown')
L=v.make(trade(stop=50.,stop_far=True,target=None),.04)
assert L['emergency']==50 and L['stop']==98
row=dict(levels=L,seen=ts('15:00').isoformat(),bar='1h',best=0.,worst=0.,touched={},order=[],complete=True)
r=v.walk(row,frame(['15:00'],[103],low=97),ts('17:00'))
assert 'guide stop first' in v.reached(r) and 'within an hour' in v.reached(r)
print('PASS guide stop name and hour ambiguity')
# New failures: partial opening/closing interval ignored with full certainty; fund intraday hole; test granularity switch.
r=update(trade(opened=ts('15:02').isoformat(),closed=ts('15:12').isoformat()),frame(['15:00','15:05','15:10'],[110,101,110]))
assert r['complete'] and not r['order'] and 'none of the levels.' in v.reached(r) and not r.get('holes')
print('GAP: two partial intervals discarded, "none" reported:',v.reached(r))
r=update(trade(market='US500',sym=None),frame(['15:00','15:15'],[101,101]))
assert r['complete'] and not r.get('holes') and 'none of the levels.' in v.reached(r)
print('GAP: missing 15:05/15:10 during a synthetic open fund session reported as no touch')
# At 15:05 after 5m tracking, switch to hourly: first full hour is 16:00, 55m coverage unknown.
row=dict(levels=v.make(trade(),None),seen=ts('15:05').isoformat(),bar='1h',best=0.,worst=0.,touched={},order=[],complete=True)
r=v.walk(row,frame(['16:00'],[101]),ts('17:00'),ts('17:00'),True)
assert r.get("holes")==1 and "Some prices were missing" in v.reached(r)
print('PASS: mixed-granularity 55m gap flagged as missing')
