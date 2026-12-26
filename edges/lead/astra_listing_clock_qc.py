"""Pre-rank listing evidence: first positive archive bar, not first executable quote.
Exact first archived day plus contemporaneous spot-pair listing notice.
No price or score read or stored.
"""
import json,datetime as dt,urllib.request,zipfile,csv,io,hashlib,concurrent.futures as cf,re
from pathlib import Path
from identity_publication_qc import fetch
cases=[
 ('LTCUSDT','115003421092',None,'now_available'),
 ('ADAUSDT','360002770711',None,'now_available'),
 ('XRPUSDT','360003376012',None,'now_available'),
 ('XLMUSDT','360004408631','2018-05-31T09:30:00Z','scheduled'),
 ('IOTAUSDT','360004408631','2018-05-31T09:30:00Z','scheduled'),
 ('ETCUSDT','360004714052','2018-06-12T02:30:00Z','scheduled'),
 ('LINKUSDT','360021982271','2019-01-16T10:00:00Z','scheduled'),
 ('DOGEUSDT','360030488211','2019-07-05T12:00:00Z','scheduled'),
 ('FTMUSDT','360029028772','2019-06-11T04:00:00Z','scheduled'),
]
def stamp(s):return dt.datetime.fromisoformat(s.replace('Z','+00:00'))
catalog=json.load(open('catalog_manifest.json'))
def check(x):
 sym,code,planned,kind=x
 item=catalog[sym][0];month=re.search(r'\d{4}-\d\d',item['key']).group()
 daily=json.load(open(f'daily/{sym}-{month}.json'));assert daily['key']==item['key']
 day=next(r[0] for r in daily['rows'] if int(r[2])>0)
 url=f'https://data.binance.vision/data/spot/daily/klines/{sym}/5m/{sym}-5m-{day}.zip';out={'symbol':sym,'source':'https://www.binance.com/en/support/announcement/detail/'+code,'article_code':code,'kind':kind,'planned_open_utc':planned,'first_catalogue_month':month,'first_positive_archive_day':day,'exact_daily_sha256':daily['sha256'],'archive_url':url}
 try:
  b=urllib.request.urlopen(url,timeout=20).read();digest=hashlib.sha256(b).hexdigest();assert digest==urllib.request.urlopen(url+'.CHECKSUM',timeout=20).read().decode().split()[0]
  with zipfile.ZipFile(io.BytesIO(b)) as z:
   assert z.namelist()==[f'{sym}-5m-{day}.csv'];ts=[]
   for row in csv.reader(io.TextIOWrapper(z.open(z.namelist()[0]))):
    if not row or row[0] in ('open_time','opentime'):continue
    assert len(row)==12;t=dt.datetime.fromtimestamp(int(row[0])/(1e6 if int(row[0])>=10**15 else 1e3),dt.timezone.utc)
    assert t.date().isoformat()==day and t.minute%5==0 and not t.second
    if int(row[8])>0:ts.append(t)
   assert ts==sorted(set(ts)) and ts
  out.update(status='verified',checksum=digest,first_positive_start=ts[0].isoformat(),first_positive_vs_announced_seconds=(ts[0]-stamp(planned)).total_seconds() if planned else None,positive_bars=len(ts))
 except Exception as e:out.update(status='unknown',reason=str(e)[:150])
 return out
if __name__=='__main__':
 src={}
 codes=sorted({c[1] for c in cases})
 with cf.ThreadPoolExecutor(max_workers=4) as p:
  for c,a in zip(codes,p.map(fetch,codes)):src[c]=a
 with cf.ThreadPoolExecutor(max_workers=4) as p:rows=list(p.map(check,cases))
 for r in rows:
  pub=src[r['article_code']].get('publication_utc')
  r.update(publication_utc=pub,first_positive_vs_publication_seconds=(stamp(r['first_positive_start'])-stamp(pub)).total_seconds() if pub and r.get('first_positive_start') else None,review_state='draft',actual_listing_utc=None,known_at=None)
 out={'state':'manual source and exact archive evidence for priority pair listings; first positive activity not actual exchange opening, original article vintage or historical receipt proof; no rank or score','sources':src,'rows':rows}
 Path('listing_clock_qc.json').write_text(json.dumps(out,indent=2)+'\n')
 for r in rows:print(r['symbol'],r['publication_utc'],r.get('first_positive_start'),r.get('first_positive_vs_announced_seconds'),r.get('first_positive_vs_publication_seconds'),r['status'])
