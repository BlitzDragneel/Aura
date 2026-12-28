"""Reuse frozen HIP3 range adapter, not prior strategy."""
import json,argparse
from pathlib import Path
from concurrent.futures import ThreadPoolExecutor,as_completed
import pyarrow as pa,pyarrow.parquet as pq,pyarrow.compute as pc
from source_qc import ROOT,COLS
from acquire_reopen import Range,Budget
from fx_fix import *
OUT=Path('checkpoints')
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
   remote=Range(url,budget);p=pq.ParquetFile(remote)
   if not set(COLS)<=set(p.schema_arrow.names):raise ValueError('columns_missing')
   groups={c:[] for c in COINS}
   for i in range(p.num_row_groups):
    t=p.read_row_group(i,columns=COLS,use_threads=False)
    t=t.filter(pc.is_in(t['coin'],value_set=pa.array(list(COINS))))
    for row in t.to_pylist():groups[row['coin']].append(row)
   r['slots']={}
   for coin,v in groups.items():
    try:
     x,outside=prepare(v,r['utc_day'],r['utc_hour'],coin)
     r['slots'][coin]=dict(eval_slot(x,coin),valid_taker_rows=len(x),out_of_hour_rows=outside)
    except Exception as e:r['slots'][coin]=status('invalid_source',type(e).__name__+':'+str(e)[:90])
   r.update(rows=p.metadata.num_rows,row_groups=p.num_row_groups)
  except Exception as e:r['slots']={c:status('missing_file',type(e).__name__+':'+str(e)[:100]) for c in COINS}
  finally:
   if remote:r.update(head_bytes=remote.size,etag=remote.etag,last_modified=remote.modified,range_bytes=remote.received,range_calls=remote.call_count,range_receipts=remote.receipts)
   else:r.update(range_bytes=0,range_calls=0)
 save(OUT/(key(r)+'.json'),r);return r
def load():
 rows=[json.loads(p.read_text()) for p in sorted(OUT.glob('*.json'))]
 assert len({key(x) for x in rows})==len(rows) and all(x['prereg']==PREREG and any(key(x)==key(y) for y in roster()) for x in rows)
 return rows
def main():
 p=argparse.ArgumentParser();p.add_argument('--limit',type=int,default=12);p.add_argument('--workers',type=int,default=6);p.add_argument('--summarize-only',action='store_true');a=p.parse_args();assert 1<=a.workers<=6
 OUT.mkdir(exist_ok=True);rows=load();keys={key(x) for x in rows};left=[x for x in roster() if key(x) not in keys];budget=Budget(rows);print('start',len(rows),'/48 reserved bytes',budget.bytes,'calls',budget.calls,flush=True)
 if not a.summarize_only:
  with ThreadPoolExecutor(max_workers=a.workers) as pool:
   fut=[pool.submit(run,x,budget) for x in left[:a.limit]]
   for z in as_completed(fut):x=z.result();print('checkpoint',key(x),flush=True)
 rows=load();print('checkpoint',len(rows),'/48 approx max bytes',budget.bytes,'calls',budget.calls,flush=True)
 if len(rows)==48:
  s=aggregate(rows);save(Path('summary.json'),s);print(json.dumps({k:v for k,v in s.items() if k!='days'},separators=(',',':')),flush=True)
 else:print('PARTIAL NOT AGGREGATED',flush=True)
if __name__=='__main__':main()
