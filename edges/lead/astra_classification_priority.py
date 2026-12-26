"""Pre-score work queue, NOT eligible monthly list.
Only completed prior daily quote turnover and trade counts, no 5m price data.
Nominal raw tickers, no boundary/identity resolution: prioritize source work,
never interpret absence from this queue as exclusion or eligibility.
"""
import json,re,datetime as dt,collections,decimal
from pathlib import Path
P=Path('.')
D=decimal.Decimal
def read(p): return json.loads(p.read_text())
cat=read(P/'catalog_manifest.json')
register=read(P/'asset_dispositions.json')
excl={s+'USDT' for s,x in register['dispositions'].items() if x['status']=='exclude'}
scoped=set(); bymonth=collections.defaultdict(list)
for s,records in cat.items():
 for i in records:
  m=re.search(r'(\d{4}-\d{2})\.zip$',i['key']).group(1)
  if '2017-10'<=m<='2026-11': scoped.add(s);bymonth[m].append((s,i))
complete=[]
for m in sorted(bymonth):
 if not all((P/'daily'/f'{s}-{m}.json').exists() for s,_ in bymonth[m]):break
 complete.append(m)
data=collections.defaultdict(dict)
for m in complete:
 for s,i in bymonth[m]:
  x=read(P/'daily'/f'{s}-{m}.json')
  assert x['key']==i['key']
  for d,vol,n in x['rows']:
   assert d not in data[s]
   data[s][dt.date.fromisoformat(d)]=(D(vol),n)
def next_month(d):
 return dt.date(d.year+(d.month==12),d.month%12+1,1)
starts=[];d=dt.date(2018,1,1)
while d.strftime('%Y-%m')<=complete[-1]:starts.append(d);d=next_month(d)
queue=collections.defaultdict(lambda:{'top50_raw':0,'top80_raw':0,'max_nominal_prior_turnover':D(0),'first_priority_month':None})
for t in starts:
 days=[t-dt.timedelta(days=i) for i in range(1,91)]
 raw=[]
 for s,rows in data.items():
  if s in excl:continue
  observed=[rows[d] for d in days if d in rows and rows[d][1]>0]
  if len(observed)<30:continue
  raw.append((s,sum((v for v,n in observed),D(0))))
 raw.sort(key=lambda a:(-a[1],a[0]))
 for pos,(s,v) in enumerate(raw[:80],1):
  q=queue[s];q['top50_raw']+=pos<=50;q['top80_raw']+=1;q['max_nominal_prior_turnover']=max(q['max_nominal_prior_turnover'],v);q['first_priority_month']=q['first_priority_month'] or t.strftime('%Y-%m')
for s,q in queue.items():
 q['max_nominal_prior_turnover']=str(q['max_nominal_prior_turnover'])
 q['classification']=register['dispositions'].get(s[:-4],{}).get('status','unclassified')
 q['symbol']=s
out={'status':'work queue only, nominal tickers, no boundary/migration eligibility determination or returns read; absence never establishes eligibility/exclusion','complete_archives_through':complete[-1],'months_considered':len(starts),'queue':sorted(queue.values(),key=lambda x:(-x['top50_raw'],-x['top80_raw'],x['symbol']))}
(P/'classification_priority.json').write_text(json.dumps(out,indent=2)+'\n')
print('months',len(starts),'complete through',complete[-1],'priority symbols',len(queue),'unclassified',sum(q['classification']=='unclassified' for q in queue.values()),'pending',[q['symbol'] for q in queue.values() if q['classification']=='pending'])
print('top 50 frequency',[q['symbol'] for q in out['queue'][:50]])
