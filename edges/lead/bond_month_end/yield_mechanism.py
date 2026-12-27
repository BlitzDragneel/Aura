"""Frozen month-end 10y CMT yield mechanism (not ETF prices, returns, or executable trades)."""
import argparse,csv,json,math,statistics,datetime as dt
from collections import defaultdict
from decimal import Decimal,InvalidOperation
from pathlib import Path
START,END='2009-01','2026-11'
def months(start=START,end=END):
 y,m=map(int,start.split('-'))
 while (key:=f'{y:04d}-{m:02d}') <= end:
  yield key
  y,m=(y+1,1) if m==12 else (y,m+1)
def num(v):
 try:
  x=Decimal(str(v))
  return x if x.is_finite() and x>=0 else None
 except (InvalidOperation,ValueError):return None
def score_months(treasury,calendar,invalid_months,start=START,end=END):
 """Expected calendar must be externally verified; no date synthesis here."""
 got=defaultdict(list);expected=defaultdict(list)
 for date,x in treasury.items():got[date[:7]].append(date)
 for date in calendar:expected[date[:7]].append(date)
 rows=[];skips=[]
 for m in months(start,end):
  ds=sorted(got[m]);ex=sorted(expected[m]);reason=[]
  if m in invalid_months:reason.append('unverified calendar or source discrepancy')
  if ds!=ex:reason.append('date roster mismatch')
  if len(ds)<11:reason.append('fewer than 11 observed sessions')
  if any(num(treasury[d]) is None for d in ds):reason.append('invalid/yield missing')
  if reason:
   skips.append(dict(month=m,reason=reason,missing=sorted(set(ex)-set(ds)),unexpected=sorted(set(ds)-set(ex))));continue
  a,b,c=ds[-11],ds[-6],ds[-1]
  primary=(num(treasury[c])-num(treasury[b]))*100
  comparator=(num(treasury[b])-num(treasury[a]))*100
  rows.append(dict(month=m,prior_start=a,entry=b,end=c,month_end_bp=float(primary),preceding_bp=float(comparator),paired_difference_bp=float(primary-comparator)))
 return rows,skips
def stats(rows,key):
 n=len(rows)
 if not n:return dict(n=0)
 vals=[r[key] for r in rows];mean=statistics.mean(vals);sd=statistics.stdev(vals) if n>1 else None
 ordse=sd/math.sqrt(n) if sd else None
 monthvalues={r['month']:r[key]-mean for r in rows}
 # Monthly lags are calendar lags, never compressed across skipped months.
 def lag(m,k):
  y,j=map(int,m.split('-'));n=12*y+j-1-k
  return f'{n//12:04d}-{n%12+1:02d}'
 gamma0=sum(x*x for x in monthvalues.values())/n
 longrun=gamma0+2*sum((1-k/4)*sum(x*monthvalues.get(lag(m,k),0) for m,x in monthvalues.items())/n for k in range(1,4))
 hacse=math.sqrt(longrun/n) if longrun>0 and n>3 else None
 return dict(n=n,mean_bp=mean,median_bp=statistics.median(vals),negative_fraction=sum(x<0 for x in vals)/n,ordinary_t=mean/ordse if ordse else None,nw_lag3_se_bp=hacse,nw_lag3_t=mean/hacse if hacse else None)
def evaluate(treasury,calendar,invalid_months,start=START,end=END):
 rows,skips=score_months(treasury,calendar,invalid_months,start,end)
 cohorts={'all':rows,'2009_2019':[r for r in rows if r['month']<'2020-01'],'2020_2026':[r for r in rows if r['month']>='2020-01'],'pre_method_2021_12':[r for r in rows if r['month']<'2021-12'],'method_transition_2021_12':[r for r in rows if r['month']=='2021-12'],'post_method_2021_12':[r for r in rows if r['month']>'2021-12']}
 metrics={g:{k:stats(rs,k) for k in ('month_end_bp','preceding_bp','paired_difference_bp')} for g,rs in cohorts.items()}
 full=not skips and len(rows)==len(list(months(start,end)))
 p=metrics['all']['paired_difference_bp']
 split=[metrics[x]['paired_difference_bp'].get('mean_bp') for x in ('2009_2019','2020_2026')]
 pm=[metrics[x]['month_end_bp'].get('mean_bp') for x in ('2009_2019','2020_2026')]
 support=full and p.get('mean_bp',0)<0 and p.get('nw_lag3_t') is not None and p['nw_lag3_t']<=-2 and all(x is not None and x<0 for x in split+pm)
 return dict(scope='mechanism only: indicative CMT yields; not ETF profits, trades or actual price returns',full_documented_coverage=full,mechanism_support=support,metrics=metrics,rows=rows,skipped=skips)
def read_rows(path,date_key,value_key=None):
 out={}
 with open(path,newline='') as f:
  for row in csv.DictReader(f):
   d=row[date_key];dt.date.fromisoformat(d)
   if d in out:raise ValueError(f'duplicate date {d}')
   out[d]=row[value_key] if value_key else True
 return out
if __name__=='__main__':
 p=argparse.ArgumentParser();p.add_argument('--treasury',required=True);p.add_argument('--calendar',required=True);p.add_argument('--calendar-audit',required=True);p.add_argument('--output',required=True);a=p.parse_args()
 t=read_rows(a.treasury,'date','yield_pct');cal=read_rows(a.calendar,'date');qa=json.loads(Path(a.calendar_audit).read_text());assert qa.get('documented_scope')=='2009-01 through 2026-11' and qa.get('date_set_verified') is True
 res=evaluate(t,cal,set(qa['invalid_months']))
 Path(a.output).write_text(json.dumps(res,indent=2,allow_nan=False)+'\n')
 print(json.dumps({k:v for k,v in res.items() if k!='rows'},indent=2,allow_nan=False))
