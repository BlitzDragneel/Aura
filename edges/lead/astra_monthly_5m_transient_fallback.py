"""One original official host fallback only for transient S3 errors.
Preserve the initial status, never retry 404 or already attempted fallback.
No price processing."""
import argparse,json,hashlib,urllib.request,pathlib,datetime
from decimal import Decimal
from monthly_5m_prestage_v4 import parse
def retry(p):
 r=json.loads(p.read_text());assert r['state']=='unknown_http' and r['http_status'] in (502,503,504) and not r.get('fallback_error')
 old=r.copy();url='https://data.binance.vision/'+r['relative_key']
 try:
  with urllib.request.urlopen(url,timeout=35) as x:raw=x.read(16_000_001)
  with urllib.request.urlopen(url+'.CHECKSUM',timeout=20) as x:digest=x.read(1024).decode().split()[0]
  h=hashlib.sha256(raw).hexdigest();assert len(raw)<=16_000_000 and h==digest.lower()
  tmp=p.with_suffix('.tmpzip');tmp.write_bytes(raw);tmp.replace(p.with_suffix('.zip'))
  m=parse(raw,r['symbol'],r['month']);d=json.loads(pathlib.Path('daily',r['symbol']+'-'+r['month']+'.json').read_text());exact={date:[Decimal(v),n] for date,v,n in d['rows']};obs={date:[Decimal(v),n] for date,(v,n) in m.pop('daily').items()}
  diffs=[day for day in sorted(set(exact)|set(obs)) if exact.get(day)!=obs.get(day)]
  r.update(m,archive_sha256=h,bytes=len(raw),daily_archive_sha256=d['sha256'],daily_count_turnover_conflict_days=diffs,archive_integrity_verified=True,score_ready=False,source='https://data.binance.vision/',initial_source_attempt=old)
  r.pop('http_status',None);r['daily_parity']='exact' if not diffs else 'quarantined_difference';r['first_day_daily_parity']='exact' if r['month']+'-01' not in diffs else 'quarantined_difference';r['irregular_clock_quarantine']=bool(r['offgrid_rows'] or r['nonstandard_close_rows']);r['receipt_utc']=datetime.datetime.now(datetime.timezone.utc).isoformat()
 except Exception as e:
  r['fallback_error']=str(e)[:180];r['fallback_source']=url
 tmp=p.with_suffix('.tmpjson');tmp.write_text(json.dumps(r,sort_keys=True)+'\n');tmp.replace(p);print(r['symbol'],r['month'],r['state'],r.get('daily_parity'),r.get('first_trade_count'),r.get('fallback_error'),flush=True)
if __name__=='__main__':
 p=argparse.ArgumentParser();p.add_argument('--since',required=True);p.add_argument('--max-files',type=int,default=5);a=p.parse_args();assert 1<=a.max_files<=5
 since=datetime.datetime.fromisoformat(a.since.replace('Z','+00:00'))
 todo=[]
 for f in sorted(pathlib.Path('monthly_5m_private_v4').glob('*.json')):
  r=json.loads(f.read_text())
  if r.get('state')=='unknown_http' and r.get('http_status') in (502,503,504) and not r.get('fallback_error') and datetime.datetime.fromisoformat(r['receipt_utc'])>=since:todo.append(f)
 for f in todo[:a.max_files]:retry(f)
