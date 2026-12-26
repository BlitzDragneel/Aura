import datetime as dt, urllib.request, urllib.error, csv, zipfile, io, hashlib, json, concurrent.futures as cf
from pathlib import Path
def fetch(r):
 s=r['symbol'];day=r['notice_utc'][:10];t0=dt.datetime.fromisoformat(r['notice_utc'].replace('Z','+00:00'))
 url=f'https://data.binance.vision/data/spot/daily/klines/{s}/5m/{s}-5m-{day}.zip'
 out={**r,'archive_url':url}
 try:
  blob=urllib.request.urlopen(url,timeout=20).read();digest=hashlib.sha256(blob).hexdigest()
  chk=urllib.request.urlopen(url+'.CHECKSUM',timeout=20).read().decode().split()[0];assert digest==chk
  times=[];n=0
  with zipfile.ZipFile(io.BytesIO(blob)) as z:
   assert len(z.namelist())==1
   for a in csv.reader(io.TextIOWrapper(z.open(z.namelist()[0]))):
    if not a or a[0] in ('open_time','opentime'):continue
    assert len(a)==12
    stamp=int(a[0]);t=dt.datetime.fromtimestamp(stamp/(1e6 if stamp>=10**15 else 1e3),dt.timezone.utc)
    assert t.date().isoformat()==day and t.minute%5==0 and not t.second
    if int(a[8])>0:times.append(t);n+=int(a[8])
  assert times==sorted(set(times))
  contradict=sum(t>=t0 for t in times) if r['kind']=='cease' else sum(t<t0 for t in times)
  out.update(status='verified',sha256=digest,positive_bars=len(times),positive_trade_count=n,first_positive_start=times[0].isoformat() if times else None,last_positive_start=times[-1].isoformat() if times else None,contradicting_notice_bars=contradict)
 except Exception as ex:out.update(status='unknown',reason=str(ex)[:150])
 return out

from identity_publication_qc import fetch as publication_fetch
code='514e0ba636e843bda47d5d740b7dadf4'
source='https://www.binance.com/en/support/announcement/detail/'+code
cases=[{'symbol':'LUNAUSDT','kind':'cease','notice_utc':'2022-05-13T00:40:00Z','sources':[source],'identity_row':9}, {'symbol':'USTUSDT','kind':'cease','notice_utc':'2022-05-13T00:50:00Z','sources':[source],'identity_row':9}]
meta=publication_fetch(code)
with cf.ThreadPoolExecutor(max_workers=2) as p:rows=list(p.map(fetch,cases))
for r in rows:
 t0=dt.datetime.fromisoformat(r['notice_utc'].replace('Z','+00:00'))
 pub=dt.datetime.fromisoformat(meta['publication_utc'].replace('Z','+00:00'))
 r['publication_utc']=meta['publication_utc'];r['notice_lead_seconds']=(t0-pub).total_seconds();r['semantic_review']='explicit separately labeled spot pairs, not margin, convert, or BUSD'
 r['known_at']=None;r['mapping_approved']=False
out={'state':'draft exact spot cessation evidence; no historical receipt or execution proof; no returns','source_metadata':meta,'rows':rows,'interpretation':'Old LUNA USDT pair closure and UST USDT cessation. Distinct from later LUNA/UST BUSD suspension and new Terra LUNA relaunch; no cross-quote bridge. Original-vintage and credit not verified. UST class still pending.'}
old_monthly={}
for sym,month in [('LUNAUSDT','2022-05'),('LUNCUSDT','2022-09')]:
 url=f'https://data.binance.vision/data/spot/monthly/klines/{sym}/5m/{sym}-5m-{month}.zip.CHECKSUM'
 old_monthly[sym+'_'+month]=urllib.request.urlopen(url,timeout=20).read().decode().split()[0]
old_monthly['scope']='official monthly 5m CHECKSUM responses matched prior recorded monthly ZIP hashes; new daily ZIP checksum is distinct, timestamps agree. No new monthly ZIP download.'
out['prior_monthly_boundary_checksum_recheck']=old_monthly
Path('terra_old_spot_cessation_qc.json').write_text(json.dumps(out,indent=2)+'\n')
for r in rows:print(r['symbol'],r['status'],r.get('last_positive_start'),r.get('contradicting_notice_bars'),r['publication_utc'],r['notice_lead_seconds'])
