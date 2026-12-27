"""Pre-score capture of previously verified public Binance announcement CMS metadata.
Current publishDate is not immutable original release/receipt, and lastUpdateTime is
not a complete revision history. Fetch known article IDs only, no prices.
"""
import argparse,datetime as dt,hashlib,json,pathlib,urllib.request,re,time
UTC=dt.timezone.utc
BASE='https://www.binance.com/bapi/composite/v1/public/cms/article/detail/query?articleCode='
def clock_ms(v):
 if type(v) is not int or not (1_400_000_000_000 < v < 2_100_000_000_000):return None
 return dt.datetime.fromtimestamp(v/1000,UTC).isoformat()
def fetch(aid):
 if not re.fullmatch(r'[0-9a-f]{32}|[0-9]{12}',aid):raise ValueError('unrecognized article code')
 url=BASE+aid
 try:
  with urllib.request.urlopen(url,timeout=15) as r:
   raw=r.read(4_000_001);status=r.status
  seen=dt.datetime.now(UTC).isoformat()
  if status!=200 or not raw or len(raw)>4_000_000:return {'article_id':aid,'state':'unavailable','http_status':status,'received_utc':seen,'endpoint':url}
  sha=hashlib.sha256(raw).hexdigest();j=json.loads(raw);d=j.get('data')
  if j.get('success') is not True or not isinstance(d,dict) or d.get('code')!=aid:return {'article_id':aid,'state':'unverified_identity','response_sha256':sha,'received_utc':seen,'endpoint':url}
  p=clock_ms(d.get('publishDate'));u=clock_ms(d.get('lastUpdateTime'));body=d.get('body')
  return {'article_id':aid,'state':'current_cms_metadata' if p else 'unverified_publish_clock','endpoint':url,'received_utc':seen,'http_status':status,'response_sha256':sha,'body_sha256':hashlib.sha256(body.encode()).hexdigest() if isinstance(body,str) else None,'title':d.get('title'),'version':d.get('version'),'publish_ms_raw':d.get('publishDate'),'current_cms_publish_utc':p,'last_update_ms_raw':d.get('lastUpdateTime'),'current_cms_last_update_utc':u,'original_revision_verified':False,'historical_receipt_verified':False,'score_ready':False}
 except Exception as e:return {'article_id':aid,'state':'unavailable','error':str(e)[:130],'received_utc':dt.datetime.now(UTC).isoformat(),'endpoint':url}
def main():
 p=argparse.ArgumentParser();p.add_argument('--input',required=True);p.add_argument('--output',required=True);p.add_argument('--skip',default='');a=p.parse_args()
 ids=[r['article_id'] for r in json.loads(pathlib.Path(a.input).read_text())['records'] if r['article_id']!=a.skip];assert 1<=len(ids)<=10 and len(ids)==len(set(ids))
 rows=[]
 for aid in ids:
  r=fetch(aid);print(aid,r.get('state'),r.get('current_cms_publish_utc'),r.get('version'),r.get('current_cms_last_update_utc'),flush=True);rows.append(r);time.sleep(.35)
  if r.get('http_status') in (403,429) or 'HTTP Error 403' in r.get('error','') or 'HTTP Error 429' in r.get('error',''):break
 pathlib.Path(a.output).write_text(json.dumps({'scope':'current metadata, not original release/receipt, no prices/outcomes','records':rows},indent=2)+'\n')
if __name__=='__main__':main()
