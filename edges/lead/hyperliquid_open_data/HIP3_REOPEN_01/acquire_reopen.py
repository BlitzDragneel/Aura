"""Bounded, resumable range-column acquisition, no raw persistence."""
import json,hashlib,threading,argparse
from urllib.request import Request,urlopen
from concurrent.futures import ThreadPoolExecutor,as_completed
from pathlib import Path
import pyarrow as pa,pyarrow.parquet as pq,pyarrow.compute as pc
from source_qc import Remote,ROOT,COLS
from reopen import *
OUT=Path('reopen_checkpoints');CAP=800_000_000;CALL_CAP=3500
class Budget:
 def __init__(self,rows):
  self.lock=threading.Lock();self.bytes=sum(r.get('range_bytes',0) for r in rows);self.calls=sum(r.get('range_calls',0) for r in rows)
class Range(Remote):
 def __init__(self,url,budget):
  super().__init__(url,budget);self.received=0;self.call_count=0
 def read(self,n=-1):
  if n<0:n=self.size-self.pos
  n=min(n,self.size-self.pos)
  if n<=0:return b''
  a,b=self.pos,self.pos+n-1
  with self.budget.lock:
   if self.budget.calls>=CALL_CAP or self.budget.bytes+n+1>CAP:raise ValueError('range_budget')
   # Count requested maximum even on interrupted transfer, no refund.
   self.budget.calls+=1;self.budget.bytes+=n+1
  self.call_count+=1;self.received+=n+1
  with urlopen(Request(self.url,headers={'Range':f'bytes={a}-{b}','If-Match':self.etag}),timeout=35) as r:
   if r.status!=206 or r.headers.get('Content-Range')!=f'bytes {a}-{b}/{self.size}' or r.headers.get('ETag')!=self.etag or r.headers.get('x-amz-request-charged'):raise ValueError('range_identity_or_response')
   data=r.read(n+1)
  if len(data)!=n:raise ValueError('range_length')
  self.pos+=len(data);self.receipts.append([a,b,hashlib.sha256(data).hexdigest()]);return data
def save(path,r):
 tmp=path.with_suffix('.tmp');tmp.write_text(json.dumps(r,separators=(',',':'))+'\n');tmp.replace(path)
def key(r):return f"{r['day']}_{r['local_hour']}"
def run(item,budget):
 r=dict(item,prereg=PREREG);remote=None
 if r['holiday']:
  r.update(slots={c:status('holiday') for c in COINS},range_bytes=0,range_calls=0)
 else:
  url=ROOT+f"date={r['utc_day']}/node_fills_by_block-{r['utc_hour']:02d}.parquet";r['url']=url
  try:
   remote=Range(url,budget)
   p=pq.ParquetFile(remote)
   if not set(COLS)<=set(p.schema_arrow.names):raise ValueError('columns_missing')
   # Read only published projected non-wallet columns for relevant hour.
   groups={c:[] for c in COINS}
   for i in range(p.num_row_groups):
    t=p.read_row_group(i,columns=COLS,use_threads=False)
    t=t.filter(pc.is_in(t['coin'],value_set=pa.array(COINS)))
    for row in t.to_pylist():groups[row['coin']].append(row)
   r['slots']={}
   for coin,v in groups.items():
    try:
     x,outside=prepare(v,r['utc_day'],r['utc_hour'],coin)
     r['slots'][coin]=dict(eval_slot(x),valid_taker_rows=len(x),out_of_hour_rows=outside)
    except Exception as exc:r['slots'][coin]=status('invalid_source',type(exc).__name__+':'+str(exc)[:90])
   r.update(rows=p.metadata.num_rows,row_groups=p.num_row_groups)
  except Exception as exc:
   r['slots']={c:status('missing_file',type(exc).__name__+':'+str(exc)[:100]) for c in COINS}
  finally:
   if remote:r.update(head_bytes=remote.size,etag=remote.etag,last_modified=remote.modified,range_bytes=remote.received,range_calls=remote.call_count,range_receipts=remote.receipts)
   else:r.update(range_bytes=0,range_calls=0)
 save(OUT/(key(r)+'.json'),r);return r
def load():
 out=[json.loads(p.read_text()) for p in sorted(OUT.glob('*.json'))]
 assert len({key(x) for x in out})==len(out) and all(x['prereg']==PREREG and any(key(x)==key(y) for y in roster()) for x in out)
 return out
def main():
 p=argparse.ArgumentParser();p.add_argument('--limit',type=int,default=12);p.add_argument('--workers',type=int,default=6);p.add_argument('--summarize-only',action='store_true');a=p.parse_args();assert 1<=a.workers<=6
 OUT.mkdir(exist_ok=True);rows=load();keys={key(x) for x in rows};left=[x for x in roster() if key(x) not in keys];budget=Budget(rows);print('start',len(rows),'/64 reserved bytes',budget.bytes,'calls',budget.calls,flush=True)
 if not a.summarize_only:
  with ThreadPoolExecutor(max_workers=a.workers) as pool:
   fut=[pool.submit(run,x,budget) for x in left[:a.limit]]
   for z in as_completed(fut):x=z.result();print('checkpoint',key(x),flush=True)
 rows=load();print('checkpoint',len(rows),'/64 approx max bytes',budget.bytes,'calls',budget.calls,flush=True)
 if len(rows)==64:
  s=aggregate(rows);save(Path('reopen_summary.json'),s);print(json.dumps({k:v for k,v in s.items() if k!='days'},separators=(',',':')),flush=True)
 else:print('PARTIAL NOT AGGREGATED',flush=True)
if __name__=='__main__':main()
