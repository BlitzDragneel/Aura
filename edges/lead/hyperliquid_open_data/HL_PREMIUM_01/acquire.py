"""Bounded anonymous AWS sponsored source. No raw retention. Day checkpoints."""
import hashlib,json,threading,argparse
from datetime import datetime,timezone
from urllib.request import Request,urlopen
from urllib.error import HTTPError
from pathlib import Path
from concurrent.futures import ThreadPoolExecutor,as_completed
import pyarrow as pa
from hl_premium_01 import *
BASE='https://aws-public-blockchain.s3.us-east-2.amazonaws.com/v1.1/hyperliquid/mainnet/'
OUT=Path('checkpoints'); COMP=1_000_000_000; DEC=4_000_000_000
def now():return datetime.now(timezone.utc).isoformat()
def save(path,x):
    tmp=path.with_suffix('.tmp');tmp.write_text(json.dumps(x,separators=(',',':'))+'\n');tmp.replace(path)
class Budget:
    def __init__(self,old):
        self.c=sum(r.get('compressed_bytes',0) for x in old for r in x['receipts'])
        self.d=sum(r.get('decoded_bytes',0) for x in old for r in x['receipts'])
        self.lock=threading.Lock()
    def reserve(self,n,cap):
        with self.lock:
            if self.c+n>COMP or self.d+cap>DEC:return False
            self.c+=n;self.d+=cap;return True
    def refund(self,c,d):
        with self.lock:self.c-=c;self.d-=d
def fetch(path,budget,maxc,maxd):
    url=BASE+path;rec={'url':url,'head_request_utc':now()};n=0;actual=0;decoded=0;reserved=False
    try:
        with urlopen(Request(url,method='HEAD'),timeout=25) as h:
            rec.update(head_status=h.status,head_receipt_utc=now(),etag=h.headers.get('ETag'),head_bytes=int(h.headers['Content-Length']),charged=h.headers.get('x-amz-request-charged'),last_modified=h.headers.get('Last-Modified'))
        n=rec['head_bytes']
        if rec['head_status']!=200 or rec['charged'] or not rec['etag'] or not 0<n<=maxc:raise ValueError('head_size_identity_or_charge')
        # A global reserved cap prevents overlapping workers exceeding limits.
        if not budget.reserve(n+1,maxd):raise ValueError('global_acquisition_cap')
        reserved=True;rec['get_request_utc']=now()
        with urlopen(url,timeout=55) as g:
            rec.update(get_status=g.status,get_etag=g.headers.get('ETag'),get_charged=g.headers.get('x-amz-request-charged'))
            if g.status!=200 or rec['get_etag']!=rec['etag'] or rec['get_charged']:raise ValueError('get_identity_or_charge')
            data=g.read(n+1);actual=len(data)
        rec.update(get_receipt_utc=now(),compressed_bytes=actual,sha256=hashlib.sha256(data).hexdigest())
        if actual!=n:raise ValueError('length_mismatch')
        with pa.CompressedInputStream(pa.BufferReader(data),'lz4') as z:raw=z.read(maxd)
        decoded=len(raw);rec.update(decoded_bytes=decoded,decoded_sha256=hashlib.sha256(raw).hexdigest())
        if decoded>=maxd:raise ValueError('decoded_object_cap')
        rec['status']='ok';return raw,rec
    except Exception as e:
        rec.update(status='error',reason=('HTTP_'+str(e.code)) if isinstance(e,HTTPError) else str(e)[:160],compressed_bytes=actual,decoded_bytes=decoded)
        return None,rec
    finally:
        if reserved: budget.refund(n+1-actual,maxd-decoded)
def day_eval(item,budget):
    day,hour=item
    raw,rec=fetch(f'asset_ctxs/{day}.csv.lz4',budget,50_000_000,125_000_000);receipts=[rec]
    ctx=None;reason=rec.get('reason','')
    if raw is not None:
        try:ctx=context(raw,day,hour)
        except Exception as e:reason=type(e).__name__+':'+str(e)[:100]
    del raw
    coins=[]
    for c in COINS:
        data,rr=fetch(f'market_data/{day}/{hour}/l2Book/{c}.lz4',budget,10_000_000,100_000_000);receipts.append(rr)
        if ctx is None:coins.append(fail(c,'context_file_'+reason,'missing_context'));continue
        if data is None:coins.append(fail(c,rr.get('reason','missing_book')));continue
        try:coins.append(evaluate(ctx[c],data,day,hour,c))
        except Exception as e:coins.append(fail(c,type(e).__name__+':'+str(e)[:100],'invalid_book'))
    row={'prereg':PREREG,'day':day,'hour':hour,'receipts':receipts,'coins':coins};save(OUT/(day+'.json'),row)
    return row
def load():
    rows=[json.loads(p.read_text()) for p in sorted(OUT.glob('*.json'))]
    assert len({x['day'] for x in rows})==len(rows) and all(x['prereg']==PREREG and (x['day'],x['hour']) in roster() for x in rows)
    return rows
def main():
    p=argparse.ArgumentParser();p.add_argument('--limit',type=int,default=20);p.add_argument('--workers',type=int,default=4);p.add_argument('--summarize-only',action='store_true');a=p.parse_args();assert 1<=a.workers<=4
    OUT.mkdir(exist_ok=True);rows=load();remaining=[x for x in roster() if x[0] not in {r['day'] for r in rows}];budget=Budget(rows)
    print('start',len(rows),'/70, bytes',budget.c,budget.d,flush=True)
    if not a.summarize_only:
        with ThreadPoolExecutor(max_workers=a.workers) as pool:
            fut={pool.submit(day_eval,x,budget):x for x in remaining[:a.limit]}
            for f in as_completed(fut):r=f.result();print('checkpoint',r['day'],flush=True)
    rows=load();print('checkpoint',len(rows),'/70 bytes',budget.c,budget.d,flush=True)
    if len(rows)==70:
        final=aggregate(rows);save(Path('summary.json'),final);print(json.dumps({k:v for k,v in final.items() if k!='days'},separators=(',',':')),flush=True)
    else:print('PARTIAL NOT AGGREGATED',flush=True)
if __name__=='__main__':main()
