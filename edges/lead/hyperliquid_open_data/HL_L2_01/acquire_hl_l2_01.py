"""Anonymous sponsored AWS source, bounded resumable acquisition. No raw writes."""
import argparse,hashlib,json,threading,time,sys
from datetime import datetime,timezone
from pathlib import Path
from urllib.request import urlopen,Request
from urllib.error import HTTPError,URLError
from concurrent.futures import ThreadPoolExecutor,as_completed
from collections import Counter
import pyarrow as pa
from hl_l2_01 import *
BASE='https://aws-public-blockchain.s3.us-east-2.amazonaws.com/v1.1/hyperliquid/mainnet/market_data/'
COMP_LIMIT=400_000_000;DECOMP_LIMIT=4_000_000_000;OBJECT_LIMIT=10_000_000;DECOMP_OBJECT_LIMIT=100_000_000
OUT=Path('checkpoints')
def now():return datetime.now(timezone.utc).isoformat()
def key(x):return f'{x[0]}_{x[1]:02d}_{x[2]}'
def write_atomic(p,x):
    tmp=p.with_suffix('.tmp');tmp.write_text(json.dumps(x,separators=(',',':'))+'\n');tmp.replace(p)
def load_existing():
    r=[]
    for p in sorted(OUT.glob('*.json')):
        f=json.loads(p.read_text());assert p.stem==key((f['day'],f['hour'],f['coin']));assert f['prereg']==PREREG
        r.append(f)
    actual={(x['day'],x['hour'],x['coin']) for x in r}
    assert len(actual)==len(r) and actual<=set(roster())
    return r
class Budget:
    def __init__(self,rows):
        self.comp=sum(x.get('receipt',{}).get('compressed_bytes',0) for x in rows)
        self.decomp=sum(x.get('receipt',{}).get('decompressed_bytes',0) for x in rows)
        self.lock=threading.Lock()
    def reserve(self,compressed,decompressed):
        with self.lock:
            if self.comp+compressed>COMP_LIMIT or self.decomp+decompressed>DECOMP_LIMIT:return False
            self.comp+=compressed;self.decomp+=decompressed;return True
    def refund(self,compressed,decompressed):
        with self.lock:self.comp-=compressed;self.decomp-=decompressed
def acquisition(item,budget):
    day,hour,coin=item;url=BASE+f'{day}/{hour}/l2Book/{coin}.lz4';rec={'url':url,'head_request_utc':now()}
    def finish(f):
        f['prereg']=PREREG;f['receipt']=rec;write_atomic(OUT/(key(item)+'.json'),f);return f
    try:
        with urlopen(Request(url,method='HEAD'),timeout=20) as r:
            rec.update(head_status=r.status,head_receipt_utc=now(),etag=r.headers.get('ETag'),head_bytes=int(r.headers['Content-Length']),last_modified=r.headers.get('Last-Modified'),request_charged=r.headers.get('x-amz-request-charged'))
        if rec['head_status']!=200 or rec['request_charged'] or not rec['etag']:return finish(failed_file(*item,'unverified_or_requester_charged','source_blocked'))
        n=rec['head_bytes']
        if n<=0:return finish(failed_file(*item,'empty_object','invalid_file'))
        if n>OBJECT_LIMIT:print(key(item),'DEFER size cap',flush=True);return None
    except HTTPError as e:
        rec.update(head_status=e.code,head_receipt_utc=now())
        if e.code in (403,404):return finish(failed_file(*item,'HTTP_'+str(e.code),'missing_file'))
        print(key(item),'DEFER head HTTP',e.code,flush=True);return None
    except Exception as e: print(key(item),'DEFER HEAD',type(e).__name__,flush=True);return None
    if not budget.reserve(n,DECOMP_OBJECT_LIMIT):print(key(item),'DEFER global cap',flush=True);return None
    consumed_comp=0;consumed_dec=0;raw=None
    try:
        rec['get_request_utc']=now()
        with urlopen(url,timeout=40) as r:
            rec.update(get_status=r.status,get_etag=r.headers.get('ETag'),get_request_charged=r.headers.get('x-amz-request-charged'))
            if r.status!=200 or r.headers.get('x-amz-request-charged') or r.headers.get('ETag')!=rec['etag']:raise ValueError('GET_identity_or_charge_mismatch')
            b=r.read(n+1);consumed_comp=len(b)
        rec.update(get_receipt_utc=now(),compressed_bytes=consumed_comp,compressed_sha256=hashlib.sha256(b).hexdigest())
        if len(b)!=n:raise ValueError('GET_length_mismatch')
        with pa.CompressedInputStream(pa.BufferReader(b),'lz4') as f:raw=f.read(DECOMP_OBJECT_LIMIT+1)
        consumed_dec=len(raw);rec.update(decompressed_bytes=consumed_dec,decompressed_sha256=hashlib.sha256(raw).hexdigest())
        if consumed_dec>DECOMP_OBJECT_LIMIT:raise ValueError('decompression_cap')
        try:f=eval_hour(raw,day,hour,coin)
        except (ValueError,KeyError,TypeError,ArithmeticError,json.JSONDecodeError) as e:f=failed_file(*item,str(e)[:100],'invalid_file')
        return finish(f)
    except HTTPError as e:
        rec.update(get_status=e.code,get_receipt_utc=now());return finish(failed_file(*item,'GET_HTTP_'+str(e.code),'missing_file'))
    except (ValueError,OSError) as e:
        if raw is None and consumed_comp==0:print(key(item),'DEFER GET',type(e).__name__,flush=True);return None
        rec.setdefault('compressed_bytes',consumed_comp);rec.setdefault('decompressed_bytes',consumed_dec)
        return finish(failed_file(*item,str(e)[:100],'invalid_file'))
    finally:budget.refund(n-consumed_comp,DECOMP_OBJECT_LIMIT-consumed_dec)
def main():
    p=argparse.ArgumentParser();p.add_argument('--limit',type=int,default=24);p.add_argument('--workers',type=int,default=6);p.add_argument('--summarize-only',action='store_true');a=p.parse_args();assert 1<=a.workers<=6
    OUT.mkdir(exist_ok=True);old=load_existing();done={(x['day'],x['hour'],x['coin']) for x in old};remaining=[x for x in roster() if x not in done]
    budget=Budget(old);print('START',len(old),len(remaining),'bytes',budget.comp,budget.decomp,flush=True)
    if not a.summarize_only:
        with ThreadPoolExecutor(max_workers=a.workers) as pool:
            fut={pool.submit(acquisition,x,budget):x for x in remaining[:a.limit]}
            for ff in as_completed(fut):
                f=ff.result()
                if f:print(key(fut[ff]),f['status'],dict(Counter(s['status'] for s in f['slots'])),flush=True)
    rows=load_existing();print('CHECKPOINT',len(rows),'/140',flush=True)
    if len(rows)==140:
        result=summary(rows);write_atomic(Path('hl_l2_01_summary.json'),result);print('FINAL',json.dumps({k:v for k,v in result.items() if k not in ('months','days')},separators=(',',':')),flush=True)
    else:
        # Never score partial runs.
        print('PARTIAL NOT SCORED',flush=True)
if __name__=='__main__':main()
