"""QC only, complete chronological monthly archives. No price reads."""
import json,re,datetime as dt,collections,decimal
from pathlib import Path
P=Path('.');r=lambda n:json.loads((P/n).read_text())
cat=r('catalog_manifest.json');reg=r('asset_dispositions_peer_20261226.json')['dispositions'];ident=r('identity_notes.json')['entries'];dlist=r('spot_delisting_register.json')['rows']
by=collections.defaultdict(list)
for s,rs in cat.items():
 for a in rs:
  m=re.search(r'(\d{4}-\d{2})\.zip$',a['key'])[1]
  if '2017-10'<=m<='2026-11':by[m].append((s,a))
months=[]
for m in sorted(by):
 if not all((P/'daily'/f'{s}-{m}.json').exists() for s,a in by[m]):break
 months.append(m)
active=collections.defaultdict(list); nrows=0; zeros=[];errors=[];counts=collections.Counter();D=decimal.Decimal
for m in months:
 for s,a in by[m]:
  data=r(f'daily/{s}-{m}.json');assert data['key']==a['key']
  for day,vol,n in data['rows']:
   nrows+=1
   d=dt.date.fromisoformat(day)
   if day[:7]!=m:errors.append((s,day,'wrong archived month'))
   if n>0:active[s].append(d)
   else:zeros.append({'symbol':s,'date':day,'class':reg[s[:-4]]['status']})
   if (D(vol)>0)!=(n>0) or D(vol)<0 or n<0:errors.append((s,day,'inconsistent trade-count and turnover'))
gaps=[]
for s,days in active.items():
 assert days==sorted(set(days))
 for a,b in zip(days,days[1:]):
  missing=(b-a).days-1
  if missing<1:continue
  z={'symbol':s,'last':a.isoformat(),'resume':b.isoformat(),'missing_days':missing,'class':reg[s[:-4]]['status'],'identity_records':sum(s in i.get('symbols',[]) for i in ident)}
  gaps.append(z);counts[z['class']]+=1
gaps.sort(key=lambda z:(-z['missing_days'],z['symbol']))
o={'state':'Calendar-gap QC only; gap not proof of outage or relisting; source verification required. No price or score read.','complete_through':months[-1],'months':len(months),'exact_archives':sum(len(by[m]) for m in months),'daily_rows':nrows,'names':len(active),'zero_trade_records':zeros,'trade_count_inconsistencies':errors,'internal_positive_day_gaps':gaps,'gap_counts_by_class':dict(counts),'class_overlay':'asset_dispositions_peer_20261226.json'}
(P/'activity_gap_qc.json').write_text(json.dumps(o,indent=2)+'\n')
print('through',months[-1],'rows',nrows,'names',len(active),'gaps',len(gaps),dict(counts),'zeros',len(zeros),'err',len(errors))
for z in gaps:print(z)
