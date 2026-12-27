"""Fixed Aug2021–Nov2026 retrospective funding-pressure context; no trades."""
import csv, json, math, statistics, datetime as dt
from collections import defaultdict
from decimal import Decimal
from pathlib import Path
START, END = dt.date(2021,8,1),dt.date(2026,11,30)
def days(a,b):
    return [(a+dt.timedelta(days=i)).isoformat() for i in range((b-a).days+1)]
def unique(rows,key,value):
    out={};seen=set()
    for row in rows:
        k=row[key]
        dt.date.fromisoformat(k)
        if k in seen: raise ValueError('duplicate date '+k)
        seen.add(k)
        v=row[value]
        if v in (None,'','.','NA'): continue
        v=Decimal(str(v))
        if not v.is_finite(): raise ValueError('nonfinite '+k)
        out[k]=v
    return out
def calc_months(ny,fred,iorb,expected,all_dates):
    expected=set(expected)
    if set(ny)!=expected or set(fred)!=expected: raise ValueError('repo calendar mismatch')
    if set(iorb)!=set(all_dates): raise ValueError('IORB calendar mismatch')
    if any(ny[d]!=fred[d] for d in expected): raise ValueError('SOFR source value discrepancy')
    groups=defaultdict(list)
    for d in sorted(expected): groups[d[:7]].append(d)
    rows={}
    for m,dates in groups.items():
        if len(dates)<6: raise ValueError('six repo observations required '+m)
        six=dates[-6:]
        s=[100*(ny[d]-iorb[d]) for d in six]
        rows[m]={'month':m,'six_repo_dates':six,'pressure_bp':float(s[-1]-sum(s[:-1])/5)}
    return rows
def paired(rows):
    q=defaultdict(list)
    for m,row in sorted(rows.items()):
        y,k=map(int,m.split('-'));q[f'{y}Q{(k-1)//3+1}'].append(row)
    complete=[]; partial=[]
    for label,ms in q.items():
        if len(ms)!=3:
            partial.append({'quarter':label,'months':[r['month'] for r in ms]});continue
        a,b,c=[r['pressure_bp'] for r in ms]
        complete.append({'quarter':label,'ordinary_mean_bp':(a+b)/2,'quarter_end_bp':c,'paired_bp':c-(a+b)/2})
    return complete,partial
def stats(x,lag=2):
    n=len(x)
    if n==0:return {'n':0,'mean_bp':None,'ordinary_t':None,'hac_t':None}
    mu=statistics.mean(x);e=[v-mu for v in x]
    gamma0=sum(z*z for z in e)/n
    lrv=gamma0+2*sum((1-k/(lag+1))*sum(e[i]*e[i-k] for i in range(k,n))/n for k in range(1,min(lag,n-1)+1))
    sd=statistics.stdev(x) if n>1 else 0
    return {'n':n,'mean_bp':mu,'median_bp':statistics.median(x),'positive_n':sum(v>0 for v in x),'positive_fraction':sum(v>0 for v in x)/n,'ordinary_t':mu/(sd/math.sqrt(n)) if sd else None,'hac_t':mu/math.sqrt(lrv/n) if lrv>0 else None,'hac_lag':lag}
def evaluate(ny,fred,iorb,expected):
    rows=calc_months(ny,fred,iorb,expected,days(START,END))
    if len(rows)!=64:raise ValueError('scope requires 64 months')
    complete,partial=paired(rows)
    if len(complete)!=20 or complete[0]['quarter']!='2021Q4' or complete[-1]['quarter']!='2026Q3': raise ValueError('scope requires exactly 20 full quarters')
    if [p['quarter'] for p in partial]!=['2021Q3','2026Q4']:raise ValueError('partial quarter mismatch')
    vals=lambda rr:[r['paired_bp'] for r in rr]
    full=stats(vals(complete)); first=stats(vals([r for r in complete if r['quarter']<'2025Q1'])); second=stats(vals([r for r in complete if r['quarter']>='2025Q1']))
    return {'scope':'2021-08–2026-11','months':list(rows.values()),'quarters':complete,'partial_quarters':partial,'paired_full':full,'paired_2021Q4_2024Q4':first,'paired_2025Q1_2026Q3':second,'negative_quarters':[r['quarter'] for r in complete if r['paired_bp']<0],'leave_one_calendar_year_out':{str(y):stats(vals([r for r in complete if not r['quarter'].startswith(str(y))])) for y in range(2021,2027)},'support_context_only':bool(full['mean_bp']>0 and first['mean_bp']>0 and second['mean_bp']>0 and full['hac_t'] is not None and full['hac_t']>=2),'limitations':'Latest-vintage aggregate rates, retrospective value dates; not prices, trade fills, P&L, causal inference, or a signal. Publication generally next repo business day.'}
def main():
    calendar=json.load(open('repo_calendar_audit.json'))
    if not calendar['date_set_verified']:raise ValueError('calendar not verified')
    result=evaluate(unique(json.load(open('nyfed_sofr.json'))['refRates'],'effectiveDate','percentRate'),unique(csv.DictReader(open('fred_sofr.csv')),'observation_date','SOFR'),unique(csv.DictReader(open('fred_iorb.csv')),'observation_date','IORB'),calendar['expected_dates'])
    result['source_attribution']=json.load(open('source_manifest.json'))['attribution']
    Path('funding_context_result.json').write_text(json.dumps(result,indent=2,allow_nan=False)+'\n')
    print(json.dumps({k:v for k,v in result.items() if k not in ('months','quarters','source_attribution')},indent=2))
if __name__=='__main__':main()
