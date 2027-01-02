"""Identical frozen suite with observation-only derived trade ledger."""
import json,sys,pathlib,suite
p=json.loads(pathlib.Path(__file__).with_name('replication_plan.json').read_text())
period=sys.argv[1]
suite.PERIODS[period]=tuple(p['periods'][period])
out=pathlib.Path(__file__).with_name(period)/'derived_ledger.jsonl'
counter={}
original=suite.base.simulate
with out.open('w') as fp:
 def observed(sym,t,b,a,trades,lev,slip):
  i=counter.get(sym,0);counter[sym]=i+1
  cost=i//60;fam=suite.FAMILIES[(i%60)//3]
  assert lev==suite.base.LEVS[i%3]
  r=original(sym,t,b,a,trades,lev,slip)
  assert cost in (0,1)
  fp.write(json.dumps(dict(symbol=sym,family=fam,leverage=lev,stress_bp_per_side=cost,dates=[x['time'][:10] for x in r['records']],returns=[x['return_pct'] for x in r['records']],reasons=[x['reason'] for x in r['records']]),allow_nan=False)+'\n')
  fp.flush()
  return r
 suite.base.simulate=observed
 sys.argv=['suite.py',period]
 suite.main()
