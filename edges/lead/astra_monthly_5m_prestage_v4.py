"""Bounded official monthly 5m acquisition before rank freeze. NO return processing.
Cache checksummed raw archives privately for future approved scoring, extract only
time/count/quote-turnover metadata; compare with pinned exact 1d daily totals.
Existing provisional nominal requests are acquisition seeds, not frozen membership.
"""
import argparse,calendar,collections,concurrent.futures as cf,csv,datetime as dt,hashlib,io,json,re,urllib.request,urllib.error,urllib.parse,zipfile
from decimal import Decimal
from pathlib import Path
UTC=dt.timezone.utc
S3='https://s3-ap-northeast-1.amazonaws.com/data.binance.vision/'
def sha(b):return hashlib.sha256(b).hexdigest()
def stamp(raw):
 i=int(raw)
 if 10**12<=i<10**14:return i*1000,'ms'
 if 10**15<=i<10**17:return i,'us'
 raise ValueError('invalid epoch')
def parse(blob,s,m):
 day=dt.date.fromisoformat(m+'-01');t0=int(dt.datetime.combine(day,dt.time(),tzinfo=UTC).timestamp())*1000000
 end=t0+calendar.monthrange(day.year,day.month)[1]*86400000000
 n={};v={};seen=set();first=None;unit=None;first_positive=None;last_positive=None;nonstandard=[];offgrid=[]
 with zipfile.ZipFile(io.BytesIO(blob)) as z:
  fname=f'{s}-5m-{m}.csv'
  if z.namelist()!=[fname]:raise ValueError('unexpected member')
  if z.getinfo(fname).file_size>60_000_000:raise ValueError('unpacked size limit')
  for r in csv.reader(io.TextIOWrapper(z.open(fname))):
   if not r or r[0] in ('open_time','opentime'):continue
   if len(r)!=12:raise ValueError('invalid schema')
   t,u=stamp(r[0]);c,cu=stamp(r[6])
   if u!=cu or (unit and u!=unit) or not t<=c<=t+600000000:raise ValueError('timestamp/close outside grid')
   if c!=t+300000000-(1 if u=='us' else 1000):nonstandard.append({'start_utc':dt.datetime.fromtimestamp(t/1e6,UTC).isoformat(),'close_offset_us':c-t})
   unit=u
   if not t0<=t<end or t in seen:raise ValueError('date/duplicate')
   if (t-t0)%300000000:offgrid.append(t)
   if seen and last>=t:raise ValueError('order')
   seen.add(t);last=t
   k=(day+dt.timedelta(days=(t-t0)//86400000000)).isoformat()
   count=int(r[8]);quote=Decimal(r[7])
   if count<0 or not quote.is_finite() or quote<0 or (count>0)!=(quote>0):raise ValueError('count/turnover')
   n[k]=n.get(k,0)+count;v[k]=v.get(k,Decimal(0))+quote
   if t==t0 and c==t+300000000-(1 if u=='us' else 1000):first=count
   if count:
    if first_positive is None:first_positive=t
    last_positive=t
 fmt=lambda t:dt.datetime.fromtimestamp(t/1000000,UTC).isoformat() if t is not None else None
 return {'day_candles':sum(1 for t in seen if t<t0+86400000000),'month_candles':len(seen),'first_trade_count':first,'timestamp_units':unit,'first_positive_start':fmt(first_positive),'last_positive_start':fmt(last_positive),'nonstandard_close_rows':nonstandard,'offgrid_rows':len(offgrid),'first_offgrid_utc':fmt(min(offgrid)) if offgrid else None,'last_offgrid_utc':fmt(max(offgrid)) if offgrid else None,'offgrid_utc_days':sorted({fmt(t)[:10] for t in offgrid}),'daily':{d:[str(v[d]),n[d]] for d in n},'state':'unknown_missing_first_candle' if first is None else 'active' if first else 'inactive_zero_trade'}
def fetch(req,cache,manifest_sha):
 s,m=req['symbol'],req['month']
 if not (s.endswith('USDT') and all(c.isalnum() for c in s[:-4]) and re.fullmatch(r'\d{4}-\d{2}',m)):raise ValueError('bad request')
 name=f'{s}-{m}';key=f'data/spot/monthly/klines/{s}/5m/{s}-5m-{m}.zip'
 p=cache/(name+'.json');raw=cache/(name+'.zip');daily=Path('daily')/(name+'.json')
 rec={'symbol':s,'month':m,'relative_key':key,'request_manifest_sha256':manifest_sha,'source':S3,'scope':'raw local only; price fields not inspected'}
 if p.exists():return json.loads(p.read_text())
 if not daily.exists():return {'symbol':s,'month':m,'state':'pending_missing_1d'}
 try:
  url=S3+urllib.parse.quote(key,safe='/')
  if raw.exists():blob=raw.read_bytes()
  else:
   with urllib.request.urlopen(url,timeout=35) as f:blob=f.read(16_000_001)
  if len(blob)>16_000_000:raise ValueError('archive size limit')
  if raw.exists() and (Path('monthly_5m_private_v2')/(name+'.json')).exists():
   old=json.loads((Path('monthly_5m_private_v2')/(name+'.json')).read_text());assert old.get('archive_integrity_verified') is True;expected=old['archive_sha256'];rec['checksum_reused_from_verified_v2']=True
  else:
   with urllib.request.urlopen(url+'.CHECKSUM',timeout=20) as f:expected=f.read(1024).decode().split()[0]
  h=sha(blob)
  if h!=expected.lower():raise ValueError('checksum mismatch')
  rec.update(archive_sha256=h,bytes=len(blob),archive_integrity_verified=True)
  if not raw.exists():
   tmp=raw.with_suffix('.tmp');tmp.write_bytes(blob);tmp.replace(raw)
  meta=parse(blob,s,m);d=json.loads(daily.read_text())
  exact={date:[Decimal(v),n] for date,v,n in d['rows']};obs={date:[Decimal(v),n] for date,(v,n) in meta.pop('daily').items()}
  diffs=[day for day in sorted(set(exact)|set(obs)) if exact.get(day)!=obs.get(day)]
  rec.update(meta,archive_sha256=h,bytes=len(blob),daily_archive_sha256=d['sha256'],daily_count_turnover_conflict_days=diffs,archive_integrity_verified=True)
  rec['daily_parity']='exact' if not diffs else 'quarantined_difference'
  rec['first_day_daily_parity']='exact' if m+'-01' not in diffs else 'quarantined_difference'
  rec['score_ready']=False # deliberate pre-score; partial close and off-grid remain quarantined, never rounded
  rec['irregular_clock_quarantine']=bool(rec['offgrid_rows'] or rec['nonstandard_close_rows'])
 except urllib.error.HTTPError as e:rec.update(state='unknown_http',http_status=e.code)
 except Exception as e:rec.update(state='unknown_error',error=str(e)[:200])
 rec['receipt_utc']=dt.datetime.now(UTC).isoformat()
 tmp=p.with_suffix('.tmpjson');tmp.write_text(json.dumps(rec,sort_keys=True)+'\n');tmp.replace(p);return rec
def run(manifest,cache,max_files):
 if not 1<=max_files<=100:raise ValueError('bounded')
 data=manifest.read_bytes();j=json.loads(data);assert j['state']=='reviewed_metadata_request_only'
 cls=json.load(open('asset_dispositions_peer_20261226.json'))['dispositions']
 req=[x for x in j['requests'] if cls[x['symbol'][:-4]]['status']=='retain' and (Path('daily')/(x['symbol']+'-'+x['month']+'.json')).exists()]
 cache.mkdir(exist_ok=True)
 pending=[x for x in req if not (cache/(x['symbol']+'-'+x['month']+'.json')).exists()][:max_files]
 with cf.ThreadPoolExecutor(max_workers=4) as ex:
  rows=list(ex.map(lambda x:fetch(x,cache,sha(data)),pending))
 for r in rows:print(r['symbol'],r['month'],r['state'],r.get('daily_parity'),r.get('bytes'),flush=True)
 print(json.dumps({'new':len(rows),'states':dict(collections.Counter(r['state'] for r in rows)),'parity':dict(collections.Counter(r.get('daily_parity','unknown') for r in rows)),'bytes':sum(r.get('bytes',0) for r in rows),'seed_requests':len(req),'manifest_sha256':sha(data),'scope':'provisional seed, no rank or score'}))
if __name__=='__main__':
 p=argparse.ArgumentParser();p.add_argument('--manifest',type=Path,required=True);p.add_argument('--cache',type=Path,required=True);p.add_argument('--max-files',type=int,required=True);a=p.parse_args();run(a.manifest,a.cache,a.max_files)
