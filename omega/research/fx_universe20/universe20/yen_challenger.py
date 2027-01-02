import json,sys,pathlib,suite
plan=json.loads(pathlib.Path(__file__).with_name('yen_challenger_plan.json').read_text())
p=sys.argv[1];suite.PERIODS[p]=tuple(plan['windows'][p]);suite.SYMS=['USDJPY']
sys.argv=['suite.py',p]
counter={}
base=suite.base.simulate
with (pathlib.Path(__file__).with_name(p)/'derived_ledger.jsonl').open('w') as fp:
 def observe(sym,t,b,a,trades,lev,slip):
  i=counter.get(sym,0);counter[sym]=i+1
  assert lev==suite.base.LEVS[i%3]
  r=base(sym,t,b,a,trades,lev,slip)
  fp.write(json.dumps({'symbol':sym,'family':suite.FAMILIES[(i%60)//3],'leverage':lev,'stress_bp_per_side':i//60,'dates':[x['time'][:10] for x in r['records']],'returns':[x['return_pct'] for x in r['records']]},allow_nan=False)+'\n');fp.flush()
  return r
 suite.base.simulate=observe;suite.main()
