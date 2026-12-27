"""Descriptive post-score annual cohorts, no new rules or promotions."""
from pathlib import Path
import hashlib,json
from yield_mechanism import stats
P=Path('yield_mechanism_result_20261227.json')
sha=hashlib.sha256(P.read_bytes()).hexdigest()
assert sha=='76e983f6bcc1fd9da9dc8fbdd7618640cf7f31fa82c2ec4791e97cb29a867833'
j=json.loads(P.read_text());r=j['rows'];assert len(r)==215 and not j['skipped'] and j['full_documented_coverage']
years=sorted({x['month'][:4] for x in r})
def cohort(rows):
 return {k:stats(rows,k) for k in ('month_end_bp','preceding_bp','paired_difference_bp')}
annual={y:cohort([x for x in r if x['month'].startswith(y)]) for y in years}
loo={y:cohort([x for x in r if not x['month'].startswith(y)]) for y in years}
for y in years:assert annual[y]['month_end_bp']['n']+loo[y]['month_end_bp']['n']==len(r)
out={'scope':'post-score descriptive annual and leave-one-calendar-year-out sensitivity; exact original 215 months retained; not validation of trading returns or new selection rules','input_sha256':sha,'annual_years':annual,'leave_one_year_out':loo,'annual_month_end_negative_years':[y for y in years if annual[y]['month_end_bp']['mean_bp']<0],'annual_paired_negative_years':[y for y in years if annual[y]['paired_difference_bp']['mean_bp']<0],'paired_loo_mean_bp_range':[min(loo[y]['paired_difference_bp']['mean_bp'] for y in years),max(loo[y]['paired_difference_bp']['mean_bp'] for y in years)],'paired_loo_hac_t_range':[min(loo[y]['paired_difference_bp']['nw_lag3_t'] for y in years),max(loo[y]['paired_difference_bp']['nw_lag3_t'] for y in years)],'month_end_loo_mean_bp_range':[min(loo[y]['month_end_bp']['mean_bp'] for y in years),max(loo[y]['month_end_bp']['mean_bp'] for y in years)]}
Path('yield_annual_sensitivity_20261227.json').write_text(json.dumps(out,indent=2,allow_nan=False)+'\n')
for y in years:print(y,annual[y]['month_end_bp']['n'],round(annual[y]['month_end_bp']['mean_bp'],3),round(annual[y]['paired_difference_bp']['mean_bp'],3))
print({k:v for k,v in out.items() if k not in ('annual_years','leave_one_year_out')})
