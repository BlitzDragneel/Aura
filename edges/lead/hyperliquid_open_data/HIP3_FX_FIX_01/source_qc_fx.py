import json,datetime as dt,math
from zoneinfo import ZoneInfo
from concurrent.futures import ThreadPoolExecutor
from collections import Counter
from pathlib import Path
import pyarrow as pa,pyarrow.compute as pc,pyarrow.parquet as pq
import acquire_reopen as source
from source_qc import ROOT,COLS
source.CAP=150_000_000;source.CALL_CAP=600
DAYS=('2026-06-10','2026-09-09','2026-11-11')
COINS={'xyz:EUR':1,'xyz:GBP':1,'xyz:JPY':-1}
def run(day,budget):
 local=dt.datetime.fromisoformat(day+'T16:00:00').replace(tzinfo=ZoneInfo('Europe/London'))
 start=local.astimezone(dt.timezone.utc).replace(tzinfo=None)
 end=start+dt.timedelta(hours=1)
 u=ROOT+f'date={start.date().isoformat()}/node_fills_by_block-{start.hour:02d}.parquet'
 out={'day':day,'utc_hour':start.hour,'url':u};r=None
 try:
  r=source.Range(u,budget);p=pq.ParquetFile(r);assert set(COLS)<=set(p.schema_arrow.names)
  groups={c:[] for c in COINS}
  for i in range(p.num_row_groups):
   t=p.read_row_group(i,columns=COLS,use_threads=False)
   t=t.filter(pc.is_in(t['coin'],value_set=pa.array(list(COINS))))
   for v in t.to_pylist():groups[v['coin']].append(v)
  out['row_count']=p.metadata.num_rows;out['markets']={}
  for c,data in groups.items():
   seen=set();good=[];bad=outside=0
   for x in data:
    if x['crossed'] is not True:continue
    try:
     tm=x['time'].replace(tzinfo=None);bl=x['block_time'].replace(tzinfo=None)
     if not start<=tm<end or not start<=bl<end:outside+=1;continue
     assert tm==bl and x['tid'] is not None and x['tid'] not in seen and x['side'] in ('A','B')
     px=float(x['px']);sz=float(x['sz']);assert px>0 and sz>0 and math.isfinite(px) and math.isfinite(sz)
     seen.add(x['tid']);good.append(((tm-start).total_seconds(),x['side'],px*sz))
    except (ValueError,AssertionError,TypeError,AttributeError):bad+=1
   entry='B' if COINS[c]==1 else 'A';exit='A' if entry=='B' else 'B'
   def window(a,b,s):return {'n':sum(a<=tm<b for tm,_,_ in good),'matching_100':sum(a<=tm<b and side==s and n>=100 for tm,side,n in good)}
   out['markets'][c]={'all_rows':len(data),'taker_valid':len(good),'invalid':bad,'out_of_hour':outside,'distinct_minutes':len({int(z[0]//60) for z in good}),'side_counts':dict(Counter(z[1] for z in good)),'entry_window':window(360,660,entry),'exit_window':window(3000,3300,exit)}
 except Exception as e:out['error']=type(e).__name__+':'+str(e)[:160]
 finally:
  if r:out.update(head_size=r.size,etag=r.etag,range_bytes=r.received,range_calls=r.call_count,range_receipts=r.receipts)
 return out
if __name__=='__main__':
 b=source.Budget([])
 with ThreadPoolExecutor(max_workers=3) as p:rows=list(p.map(lambda d:run(d,b),DAYS))
 result={'columns':COLS,'reserved_bytes':b.bytes,'range_calls':b.calls,'results':rows}
 Path('source_qc_fx.json').write_text(json.dumps(result,separators=(',',':'))+'\n')
 for r in rows:print(r['day'],r.get('utc_hour'),r.get('error'),r.get('markets'),flush=True)
 print('bytes',b.bytes,'calls',b.calls)
