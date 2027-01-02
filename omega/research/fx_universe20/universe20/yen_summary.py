import json,pathlib,math,numpy as np,pandas as pd
root=pathlib.Path(__file__).resolve().parent
prior=['202206','202308','202402','202602'];original=['202506','202508'];fresh=['202005','202108']
plan=json.loads((root/'yen_challenger_plan.json').read_text());primary=json.loads((root/'replication_plan.json').read_text())
all_periods=sorted(prior+original+fresh);bounds=primary['periods']|plan['windows']
rows=[]
for p in all_periods:
 d=json.loads((root/p/'suite.json').read_text())['symbols']['USDJPY']
 for lev in (5,10,25):
  z=next((r for r in d['rows'] if r['family']=='liquidity_sweep12' and r['leverage']==lev and r['stress_bp_per_side']==1),None)
  rows.append(dict(period=p,leverage=lev,cohort='extra_challenge' if p in fresh else 'initial_independent' if p in prior else 'discovery',row=z,qc_failed=d.get('qc_failed')))
stats=[]
for lev in (5,10,25):
 z=[r for r in rows if r['leverage']==lev and r['row'] is not None]
 h=[r for r in z if r['cohort']!='discovery']
 def metric(q):
  return dict(windows=len(q),positive=sum(x['row']['return_pct']>0 for x in q),trades=sum(x['row']['trades'] for x in q),missed=sum(x['row']['missed'] for x in q),liquidations=sum(x['row']['liquidated'] for x in q),compounded_sample_return_pct=100*(math.prod(1+x['row']['return_pct']/100 for x in q)-1),largest_within_month_drawdown_pct=max(x['row']['max_drawdown_pct'] for x in q),best_day=max(x['row']['best_day'] for x in q),worst_day=min(x['row']['worst_day'] for x in q))
 stats.append(dict(leverage=lev,all_sample=metric(z),independent_sample=metric(h),extra_challenge=metric([r for r in h if r['cohort']=='extra_challenge'])))
rng=np.random.default_rng(1701);sums=np.zeros(50000);ns=np.zeros(50000);coverage=0
for p in prior+fresh:
 data=[json.loads(x) for x in (root/p/'derived_ledger.jsonl').read_text().splitlines()]
 r=next((v for v in data if v['symbol']=='USDJPY' and v['family']=='liquidity_sweep12' and v['leverage']==5 and v['stress_bp_per_side']==1),None)
 if r is None:continue
 start,end=bounds[p][2:];d=pd.Series(0.,index=pd.bdate_range(start,end,inclusive='left'))
 for day,ret in zip(r['dates'],r['returns']):d.loc[pd.Timestamp(day)]+=np.log1p(ret/100)
 blocks=np.asarray([(float(v.sum()),len(v)) for _,v in d.groupby(d.index.to_period('W-SUN'))])
 ix=rng.integers(0,len(blocks),size=(len(sums),len(blocks)));q=blocks[ix].sum(axis=1);sums+=q[:,0];ns+=q[:,1];coverage+=1
lb=float(100*np.expm1(np.quantile(sums/ns,.0005))) if coverage==6 else None
p5=stats[0]['independent_sample']
desc=p5['windows']==6 and p5['positive']==6 and p5['trades']>=60 and p5['missed']==0 and p5['liquidations']==0
result={'plan':plan,'rows':rows,'stats':stats,'descriptive_pass':desc,'weekly_familywise_daily_lower_pct_exploratory':lb,'qualified':bool(desc and lb is not None and lb>0),'limitation':'Candidate chosen after previous four independent outcomes, so combined interval is exploratory, not independent statistical proof. Extra challenge two untouched windows; nonconsecutive sample months, not annual performance; quote proxy, modeled not broker fills; no live promotion.','source_manifest':sum((json.loads((root/p/'source_manifest.json').read_text()) for p in fresh),[])}
(root/'yen_challenger_summary.json').write_text(json.dumps(result,indent=2,allow_nan=False))
print(json.dumps({k:v for k,v in result.items() if k not in ('plan','rows','source_manifest','limitation')},indent=2))
for row in rows:
 if row['leverage']==5:print(row['period'],row['cohort'],row['row']['return_pct'] if row['row'] else None)
