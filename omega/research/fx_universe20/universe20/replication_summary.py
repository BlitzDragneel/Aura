"""Evaluate frozen multi-year replication, no post-hoc thresholds or selected-only tests."""
import json, pathlib, math,csv
import numpy as np,pandas as pd
root=pathlib.Path(__file__).resolve().parent
plan=json.loads((root/'replication_plan.json').read_text())
pre=json.loads((root/'replication_preselection.json').read_text())
preselected={tuple(x) for x in pre['asset_family_pairs']}
periods=list(plan['periods'])
results={};ledgers={};allrows=[];sources=[]
for p in periods:
 q=json.loads((root/p/'suite.json').read_text())
 assert len(q['symbols'])==5
 results[p]=q
 sources+=json.loads((root/p/'source_manifest.json').read_text())
 ledger=[json.loads(x) for x in (root/p/'derived_ledger.jsonl').read_text().splitlines()]
 ledgers[p]={(x['symbol'],x['family'],x['leverage'],x['stress_bp_per_side']):x for x in ledger}
 for sym,v in q['symbols'].items():
  for z in v['rows']:
   r=ledgers[p][sym,z['family'],z['leverage'],z['stress_bp_per_side']]
   assert len(r['dates'])==z['trades']==len(r['returns'])
   assert abs(100*(np.prod(1+np.array(r['returns'])/100)-1)-z['return_pct'])<1e-7
   allrows.append(dict(period=p,symbol=sym,**z))
def day_blocks(p,r):
 start,end=plan['periods'][p][2:]
 days=pd.bdate_range(start,end,inclusive='left'); daily=pd.Series(0.,index=days)
 for d,x in zip(r['dates'],r['returns']):
  if x<=-100:raise ValueError('account exhausted')
  daily.loc[pd.Timestamp(d)]+=np.log1p(x/100)
 # group business days on calendar weeks; retain complete no-trade days
 blocks=[(float(x.sum()),len(x)) for _,x in daily.groupby(daily.index.to_period('W-SUN'))]
 return np.asarray(blocks,float)
def lower_ci(keys,key):
 if len(keys)!=len(periods):return None
 # calendar-week blocks sampled independently within each test-month stratum.
 # Bonferroni one-sided family lower bound for 100 asset-rule pairs; no claim of true confidence under regime shifts.
 rng=np.random.default_rng(1701)
 sums=np.zeros(30000); n=np.zeros(30000)
 for p in keys:
  z=day_blocks(p,ledgers[p][(*key,1)])
  ix=rng.integers(0,len(z),size=(len(sums),len(z)))
  samples=z[ix].sum(axis=1);sums+=samples[:,0];n+=samples[:,1]
 return float(np.expm1(np.quantile(sums/n,.0005))*100)
rows=[]
for sym in results[periods[0]]['symbols']:
 for family in results[periods[0]]['families']:
  for lev in [5,10,25]:
   key=(sym,family,lev)
   z={p:next((q for q in results[p]['symbols'][sym]['rows'] if q['family']==family and q['leverage']==lev and q['stress_bp_per_side']==1),None) for p in periods}
   valid={p:r for p,r in z.items() if r is not None}
   rr=[q['return_pct'] for q in valid.values()]
   trades=sum(q['trades'] for q in valid.values());missed=sum(q['missed'] for q in valid.values());liqs=sum(q['liquidated'] for q in valid.values())
   full=len(valid)==4; all_positive=full and all(v>0 for v in rr)
   nominal=full and trades>=50 and all_positive and missed==0 and liqs==0
   lb=lower_ci(list(valid),key) if lev==5 and full and trades>=50 else None
   qualifies=nominal and lev==5 and lb is not None and lb>0
   rows.append(dict(symbol=sym,family=family,leverage=lev,preselected=(sym,family) in preselected,valid_periods=len(valid),positive_periods=sum(v>0 for v in rr),period_returns={p:q['return_pct'] if q is not None else None for p,q in z.items()},trades=trades,missed=missed,liqs=liqs,worst_drawdown=max([0]+[q['max_drawdown_pct'] for q in valid.values()]),geometric_account_return=100*(math.prod(1+x/100 for x in rr)-1) if rr else None,descriptive_full_pass=nominal,weekly_block_daily_lower_pct=lb,primary_screen=qualifies))
summary={'plan':plan,'preselected':pre,'source_qc':{p:{s:{k:v for k,v in q.items() if k!='rows'} for s,q in results[p]['symbols'].items()} for p in periods},'archive_manifest':sources,'scored_variant_count':len(allrows),'primary_universe_count':sum(z['leverage']==5 for z in rows),'full_primary_coverage':sum(z['leverage']==5 and z['valid_periods']==4 for z in rows),'primary_nominal_pass':sum(z['descriptive_full_pass'] and z['leverage']==5 for z in rows),'primary_statistical_pass':sum(z['primary_screen'] for z in rows),'preselected_primary_nominal_pass':sum(z['preselected'] and z['descriptive_full_pass'] and z['leverage']==5 for z in rows),'preselected_primary_statistical_pass':sum(z['preselected'] and z['primary_screen'] for z in rows),'rows':rows}
(root/'replication_summary.json').write_text(json.dumps(summary,indent=2,allow_nan=False))
with (root/'replication_variants.csv').open('w') as fp:
 w=csv.DictWriter(fp,fieldnames=list(allrows[0]));w.writeheader();w.writerows(allrows)
print(json.dumps({k:v for k,v in summary.items() if k not in ('plan','preselected','source_qc','archive_manifest','rows')},indent=2))
for R in [z for z in rows if z['leverage']==5 and z['preselected']]:
 print(R['symbol'],R['family'],'period_returns',R['period_returns'],'trades',R['trades'],'miss',R['missed'],'DD',round(R['worst_drawdown'],2),'LB',R['weekly_block_daily_lower_pct'],'pass',R['primary_screen'])
