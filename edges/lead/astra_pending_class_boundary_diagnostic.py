"""Only nominal pending-class top80 work-queue rows, not final eligible rankings.
Exact boundary metadata diagnostic, no returns, no approval of class.
"""
import json,re,datetime as dt,collections,decimal
from pathlib import Path
D=decimal.Decimal
def read(p):return json.loads(Path(p).read_text())
def run():
 cat=read('catalog_manifest.json');reg=read('asset_dispositions.json')['dispositions'];q=read('classification_priority.json');last=q['complete_archives_through']
 excluded={s+'USDT' for s,r in reg.items() if r['status']=='exclude'};pending={s+'USDT' for s,r in reg.items() if r['status']=='pending'}
 data=collections.defaultdict(dict)
 for s,records in cat.items():
  if s in excluded:continue
  for i in records:
   m=re.search(r'(\d{4}-\d{2})\.zip$',i['key']).group(1)
   if not '2017-10'<=m<=last:continue
   a=read(f'daily/{s}-{m}.json');assert a['key']==i['key']
   for day,v,n in a['rows']:data[s][dt.date.fromisoformat(day)]=(D(v),n)
 t=dt.date(2018,1,1);out=[]
 while t.strftime('%Y-%m')<=last:
  ds=[t-dt.timedelta(days=i) for i in range(1,91)];raw=[]
  for s,rows in data.items():
   obs=[rows[d] for d in ds if d in rows and rows[d][1]>0]
   if len(obs)>=30:raw.append((s,sum((v for v,n in obs),D(0))))
  raw.sort(key=lambda a:(-a[1],a[0]))
  for i,(s,v) in enumerate(raw[:80],1):
   if s in pending:out.append({'symbol':s,'month':t.strftime('%Y-%m'),'raw_priority_band':'top50' if i<=50 else '51_to_80'})
  t=dt.date(t.year+(t.month==12),t.month%12+1,1)
 counts=collections.Counter(r['symbol'] for r in out)
 old={r['symbol']:r['top80_raw'] for r in q['queue'] if r['classification']=='pending'};assert dict(counts)==old
 manifest={'state':'reviewed_metadata_request_only','requests':sorted([{'symbol':r['symbol'],'month':r['month']} for r in out],key=lambda x:(x['month'],x['symbol'])),'note':'Only raw nominal pending-class top80 work queue requests. Not approved rank or eligible list.'}
 Path('pending_class_boundary_requests.json').write_text(json.dumps(manifest,indent=2)+'\n')
 Path('pending_class_raw_priority_rows.json').write_text(json.dumps({'state':'diagnostic only, no final membership or return score','complete_through':last,'pending_classes':sorted(pending),'rows':out},indent=2)+'\n')
 print(len(out),dict(counts))
if __name__=='__main__':run()
