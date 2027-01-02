"""Past-window-only fixed selection; monthly sleeve replay, no live/promotion."""
import json,pathlib,math
root=pathlib.Path(__file__).resolve().parent
plan=json.loads((root/'selector_plan.json').read_text())
periods=plan['windows']
data={p:json.loads((root/p/'suite.json').read_text()) for p in periods}
symbols=list(data[periods[0]]['symbols']);fams=data[periods[0]]['families']
lookup={p:{(s,z['family']):z for s,v in d['symbols'].items() for z in v['rows'] if z['leverage']==5 and z['stress_bp_per_side']==1} for p,d in data.items()}
out=[]
for i,p in enumerate(periods):
 if i<2:continue
 prior=periods[:i];selected=[]
 for s in symbols:
  c=[]
  for f in fams:
   rs=[lookup[h].get((s,f)) for h in prior]
   if any(r is None for r in rs):continue
   rets=[r['return_pct'] for r in rs]
   if min(rets)<=0 or sum(r['trades'] for r in rs)<20 or sum(r['missed']+r['liquidated'] for r in rs)>0:continue
   c.append((min(rets),sum(rets)/len(rets),f))
  c.sort(key=lambda x:(-x[0],-x[1],x[2]))
  f=c[0][2] if c else None;z=lookup[p].get((s,f))
  selected.append(dict(symbol=s,family=f,prior_min=c[0][0] if c else None,available=bool(z),outcome=z['return_pct'] if z else 0.0,trades=z['trades'] if z else 0))
 ret=sum(z['outcome'] for z in selected)/len(symbols)
 baseline=sum(z['return_pct'] for z in lookup[p].values())/(len(symbols)*len(fams))
 out.append(dict(period=p,prior=prior,selected=selected,selector_return=ret,all_rule_equal_sleeve_return=baseline))
result={'plan':plan,'rows':out,'selector_compounded':100*(math.prod(1+z['selector_return']/100 for z in out)-1),'baseline_compounded':100*(math.prod(1+z['all_rule_equal_sleeve_return']/100 for z in out)-1),'note':'Exploratory prior-window selection; no combined intramonth drawdown, no live orders.'}
(root/'selector_result.json').write_text(json.dumps(result,indent=2,allow_nan=False))
print(json.dumps(result,indent=2))
