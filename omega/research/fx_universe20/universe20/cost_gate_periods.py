"""Produce period-level diagnostics and split complete derived CSV by cell."""
import csv,pathlib,json,numpy as np
r=pathlib.Path('.');period_agg={}
for period in ['202104','202410']:
 d=json.load(open(period+'/cost_gate_result.json'));period_agg[period]={}
 for lev in (1,5,10,25):
  for bps in (0,1):
   for var in ('original','gate_only','cap_only','both'):
    rows=[x for a in d['symbols'].values() for x in a['rows'] if x['leverage']==lev and x['stress_bp_per_side']==bps and x['variant']==var]
    if not rows:continue
    period_agg[period][f'{lev}x/{bps}bp/{var}']={'asset_rule_cells':len(rows),'mean_month_return_pct':float(np.mean([x['return_pct'] for x in rows])),'trades':sum(x['trades'] for x in rows),'rejected':sum(x['rejected'] for x in rows),'missed':sum(x['missed'] for x in rows),'liquidations':sum(x['liquidated'] for x in rows),'max_drawdown_pct':max(x['max_drawdown_pct'] for x in rows),'best_day_pct':max(x['best_day'] for x in rows),'worst_day_pct':min(x['worst_day'] for x in rows),'nominal_max_risk_pct':max(x['nominal_risk_max'] for x in rows)}
(r/'cost_gate_period_aggregates.json').write_text(json.dumps(period_agg,indent=2,allow_nan=False))
with open('cost_gate_variants.csv') as f:
 reader=csv.DictReader(f);cols=reader.fieldnames;data={}
 for row in reader:data.setdefault((row['period'],row['symbol']),[]).append(row)
for (period,sym),rows in data.items():
 with open(f'cost_gate_{period}_{sym}.csv','w',newline='') as f:
  w=csv.DictWriter(f,fieldnames=cols);w.writeheader();w.writerows(rows)
