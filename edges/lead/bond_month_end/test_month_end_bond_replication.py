from month_end_bond_replication import *
import math
days=['2009-01-21','2009-01-22','2009-01-23','2009-01-26','2009-01-27','2009-01-28','2009-01-29','2009-01-30']
closes={(s,d):100 for s in TICKERS for d in days}
closes['LQD',days[-1]]=102
dist=[('LQD',days[-6],1),('LQD',days[-1],2),('MBB',days[-3],1)]
r=evaluate(days,closes,dist,first='2009-01',last='2009-01')[0]
assert r['entry_date']=='2009-01-23' and r['exit_date']=='2009-01-30'
assert math.isclose(r['LQD_gross_return'],.04)
assert math.isclose(r['MBB_gross_return'],.01)
assert math.isclose(r['equal_weight_net_return'],.0125-.0003)
try:evaluate(days,{k:v for k,v in closes.items() if k!=('TIP',days[-1])},dist)
except ValueError:pass
else:raise AssertionError('missing price accepted')
try:evaluate(days,closes,[('LQD','2009-01-24',1)])
except ValueError:pass
else:raise AssertionError('non-session ex-date accepted')
try:evaluate(days,closes,[('LQD',days[-1],-1)])
except ValueError:pass
else:raise AssertionError('negative payout accepted')
print('7 synthetic checks passed; no market data or result')
