"""All matched variants, paired calendar-week uncertainty. Aggregate derived evidence only."""
import json,pandas as pd,numpy as np,csv
from pathlib import Path
root=Path(__file__).resolve().parent
p=json.loads((root/'cost_gate_windows.json').read_text())
periods=list(p['periods']);variants=p['model_variants'];rows={};qc={};days={}
for period in periods:
 r=json.loads((root/period/'cost_gate_result.json').read_text());qc[period]={}
 dates=pd.date_range(p['periods'][period][2],p['periods'][period][3],inclusive='left');days[period]=[x.strftime('%Y-%m-%d') for x in dates]
 for sym,v in r['symbols'].items():
  qc[period][sym]={k:v[k] for k in ['qc','qc_failed'] if k in v}
  for x in v['rows']:rows[period,sym,x['family'],x['leverage'],x['stress_bp_per_side'],x['variant']]=x
families=list(dict.fromkeys(k[2] for k in rows))
keys=[(s,f) for s in p['assets'] for f in families]
complete=[k for k in keys if all((period,*k,5,1,'original') in rows for period in periods)]
rng=np.random.default_rng(20270102)
# Sample the same calendar weeks across every cell for each bootstrap draw, stratified by period.
weights={}
B=40000
for period in periods:
 ds=pd.DatetimeIndex(days[period]);week=ds.to_period('W-SUN');groups=[np.where(week==w)[0] for w in week.unique()]
 select=rng.integers(0,len(groups),size=(B,len(groups)))
 w=np.zeros((B,len(ds)),dtype=np.int16)
 for j,g in enumerate(groups):w[:,g]=(select==j).sum(axis=1)[:,None]
 weights[period]=w
den=sum(w.sum(axis=1) for w in weights.values())
def daily(key,period,lev,bps,var):
 r=rows[period,*key,lev,bps,var]
 return np.array([r['days'].get(d,0.) for d in days[period]])
def lower(key,lev,bps,var,paired=False):
 n=np.zeros(B)
 for period in periods:
  x=daily(key,period,lev,bps,var)
  if paired:x=x-daily(key,period,lev,bps,'original')
  n+=weights[period]@x
 return float(np.quantile(n/den,.0005))
summary={'scope':'Two disjoint sampled months, 20 fixed signal families; individual sleeves not a portfolio. Calendar-week stratified bootstrap exploratory with few blocks, zero-trade days included; no promotion.','qc':qc,'scored_runs':len(rows),'complete_primary_cells':len(complete),'expected_primary_cells':len(keys),'primary':[],'aggregate':{},'descriptive_pass':[],'statistical_pass':[]}
with (root/'cost_gate_variants.csv').open('w',newline='') as fp:
 fields=['period','symbol','family','leverage','stress_bp_per_side','variant','candidates','missed','rejected','embargo','trades','wins','return_pct','max_drawdown_pct','liquidated','best_day','worst_day','days_ge20','nominal_risk_max','ordinary_trades','high_spread_trades','ordinary_avg_pct','high_spread_avg_pct']
 w=csv.DictWriter(fp,fieldnames=fields);w.writeheader()
 for k,x in sorted(rows.items()):w.writerow(dict(period=k[0],symbol=k[1],**{f:x[f] for f in fields if f not in ('period','symbol')}))
for key in complete:
 x={'symbol':key[0],'family':key[1]}
 for var in variants:
  rr=[rows[period,*key,5,1,var] for period in periods]
  x[var]={'monthly':[r['return_pct'] for r in rr],'compound_sample_pct':float(100*(np.prod([1+r['return_pct']/100 for r in rr])-1)),'trades':sum(r['trades'] for r in rr),'missed':sum(r['missed'] for r in rr),'rejected':sum(r['rejected'] for r in rr),'max_dd':max(r['max_drawdown_pct'] for r in rr),'liquidations':sum(r['liquidated'] for r in rr)}
 z=x['both'];z['lower99_95_daily_pct']=lower(key,5,1,'both');z['paired_lower99_95_daily_pct']=lower(key,5,1,'both',True)
 qualifies=all(r>0 for r in z['monthly']) and z['trades']>=30 and z['missed']==z['liquidations']==0
 if qualifies:summary['descriptive_pass'].append([*key])
 if qualifies and min(z['lower99_95_daily_pct'],z['paired_lower99_95_daily_pct'])>0:summary['statistical_pass'].append([*key])
 summary['primary'].append(x)
for lev in p['leverage']:
 for bps in p['stress_bp_each']:
  for var in variants:
   rr=[rows[period,*key,lev,bps,var] for key in complete for period in periods]
   daily_vals=np.concatenate([daily(key,period,lev,bps,var) for key in complete for period in periods]) if rr else np.array([0.])
   summary['aggregate'][f'{lev}x/{bps}bp/{var}']={'mean_month_return_pct':float(np.mean([r['return_pct'] for r in rr])) if rr else None,'median_month_return_pct':float(np.median([r['return_pct'] for r in rr])) if rr else None,'trades':sum(r['trades'] for r in rr),'liquidations':sum(r['liquidated'] for r in rr),'rejected':sum(r['rejected'] for r in rr),'missed':sum(r['missed'] for r in rr),'max_dd':max([0]+[r['max_drawdown_pct'] for r in rr]),'positive_cells_both':sum(all(rows[period,*key,lev,bps,var]['return_pct']>0 for period in periods) for key in complete),'daily_instances':len(daily_vals),'best_day':float(max(daily_vals)),'worst_day':float(min(daily_vals)),'days_ge20':int(np.sum(daily_vals>=20)),'days_ge60':int(np.sum(daily_vals>=60)),'mean_daily_pct':float(np.mean(daily_vals))}
(root/'cost_gate_summary.json').write_text(json.dumps(summary,indent=2,allow_nan=False))
print(json.dumps({k:summary[k] for k in ['scored_runs','complete_primary_cells','expected_primary_cells','descriptive_pass','statistical_pass']},indent=2))
for k,v in summary['aggregate'].items():
 if '/1bp/' in k:print(k,v)
