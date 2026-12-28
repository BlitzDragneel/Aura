import io,json,re,datetime,hashlib
from urllib.request import Request,urlopen
from pathlib import Path
from collections import Counter,defaultdict
import pyarrow.parquet as pq
import pyarrow.compute as pc
import pyarrow as pa
ROOT='https://aws-public-blockchain.s3.us-east-2.amazonaws.com/v1.1/hyperliquid/parquet/fills/'
DAYS=['2026-04-01','2026-08-03','2026-12-01']
NAMES=['xyz:GOLD','xyz:SILVER','xyz:SP500','xyz:XYZ100','xyz:EURUSD','xyz:USDJPY','xyz:GBPUSD']
COLS=['coin','time','block_time','tid','crossed','side','px','sz']
class Budget:
    def __init__(self):self.bytes=0;self.calls=0
class Remote(io.RawIOBase):
    def __init__(self,url,budget):
        self.url=url;self.budget=budget;self.pos=0;self.receipts=[]
        with urlopen(Request(url,method='HEAD'),timeout=25) as r:
            self.etag=r.headers.get('ETag');self.size=int(r.headers['Content-Length']);self.modified=r.headers.get('Last-Modified')
            if not self.etag or r.status!=200 or r.headers.get('x-amz-request-charged'):raise ValueError('bad_head')
    def readable(self):return True
    def seekable(self):return True
    def tell(self):return self.pos
    def seek(self,off,whence=0):
        p=off+(self.pos if whence==1 else self.size if whence==2 else 0)
        if p<0:raise ValueError('negative_seek')
        self.pos=p;return p
    def read(self,n=-1):
        if n<0:n=self.size-self.pos
        n=min(n,self.size-self.pos)
        if n<=0:return b''
        if self.budget.calls>=1000 or self.budget.bytes+n>150_000_000:raise ValueError('range_budget')
        a,b=self.pos,self.pos+n-1;self.budget.calls+=1
        with urlopen(Request(self.url,headers={'Range':f'bytes={a}-{b}','If-Match':self.etag}),timeout=30) as r:
            if r.status!=206 or r.headers.get('Content-Range')!=f'bytes {a}-{b}/{self.size}' or r.headers.get('ETag')!=self.etag or r.headers.get('x-amz-request-charged'):raise ValueError('range_identity_or_response')
            data=r.read(n+1)
        self.budget.bytes+=len(data);self.pos+=len(data)
        if len(data)!=n:raise ValueError('range_length')
        self.receipts.append([a,b,hashlib.sha256(data).hexdigest()])
        return data
    def readinto(self,b):
        data=self.read(len(b));b[:len(data)]=data;return len(data)
def qc(day,budget):
    url=ROOT+f'date={day}/node_fills_by_block-15.parquet'
    r=Remote(url,budget);f=pq.ParquetFile(r)
    if not set(COLS)<=set(f.schema_arrow.names):raise ValueError('missing_columns')
    count=Counter();groups=defaultdict(list)
    for i in range(f.num_row_groups):
        t=f.read_row_group(i,columns=COLS,use_threads=False)
        t=t.filter(pc.is_in(t['coin'],value_set=pa.array(NAMES)))
        for x in t.to_pylist():groups[x['coin']].append(x)
    start=datetime.datetime.fromisoformat(day+'T15:00:00');end=start+datetime.timedelta(hours=1)
    out={}
    for c in NAMES:
        rows=groups[c];take=[x for x in rows if x['crossed'] is True]
        good=[x for x in take if x['time'] is not None and x['block_time'] is not None and x['tid'] is not None and x['px'] is not None and x['sz'] is not None and x['px']>0 and x['sz']>0 and x['side'] in ('A','B')]
        ts=[x['time'].replace(tzinfo=None) for x in good];ms=[int((x['block_time'].replace(tzinfo=None)-x['time'].replace(tzinfo=None)).total_seconds()*1000) for x in good]
        unique=sorted(set(ts));gaps=[(b-a).total_seconds() for a,b in zip(unique,unique[1:])]
        out[c]={'rows':len(rows),'taker':len(take),'valid_taker':len(good),'unique_tid':len({x['tid'] for x in good}),'in_hour':sum(start<=x<end for x in ts),'distinct_minutes':len({x.replace(second=0,microsecond=0) for x in ts if start<=x<end}),'side_counts':dict(Counter(x['side'] for x in good)),'first_offset_seconds':(min(ts)-start).total_seconds() if ts else None,'last_offset_seconds':(max(ts)-start).total_seconds() if ts else None,'max_gap_seconds':max(gaps) if gaps else None,'block_time_minus_event_ms_range':[min(ms),max(ms)] if ms else None}
    return {'day':day,'url':url,'head_size':r.size,'etag':r.etag,'last_modified':r.modified,'rows':f.metadata.num_rows,'row_groups':f.num_row_groups,'fields':{k:str(f.schema_arrow.field(k).type) for k in COLS},'range_receipts':r.receipts,'markets':out}
def main():
    b=Budget();result=[]
    for d in DAYS:
        try:
            x=qc(d,b);result.append(x);print(d,'ok',x['rows'],{k:v['taker'] for k,v in x['markets'].items()},b.calls,b.bytes,flush=True)
        except Exception as e:result.append({'day':d,'error':type(e).__name__+':'+str(e)[:200]});print(d,'error',result[-1],flush=True)
    Path('source_qc.json').write_text(json.dumps({'network_bytes':b.bytes,'range_calls':b.calls,'columns':COLS,'results':result},separators=(',',':'))+'\n')
if __name__=='__main__':main()
