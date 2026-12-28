"""Bounded public Hyperliquid AWS L2 source QC, NOT a trading test."""
import json,hashlib,re
from pathlib import Path
from datetime import datetime,timezone,timedelta
from decimal import Decimal
from collections import Counter
import pyarrow as pa
from statistics import median
import math
def decode(b,limit=100_000_000):
    with pa.CompressedInputStream(pa.BufferReader(b),'lz4') as f:
        raw=f.read(limit+1)
    if len(raw)>limit:raise ValueError('decompressed cap')
    return raw
def outer_ns(s):
    # Outer timestamps lack a UTC offset. Compute a wall-clock projection for internal QC only.
    m=re.fullmatch(r'(\d{4}-\d\d-\d\dT\d\d:\d\d:\d\d)\.(\d{1,9})',s)
    if not m:raise ValueError('unexpected unzoned time format')
    return int(datetime.fromisoformat(m[1]).replace(tzinfo=timezone.utc).timestamp())*1_000_000_000+int(m[2].ljust(9,'0'))
def pos(x):
    a=Decimal(x)
    if not a.is_finite() or a<=0:raise ValueError('invalid book number')
    return a
def parse(s,coin):
    row=json.loads(s); t=outer_ns(row['time']);d=row['raw']['data']
    if row['raw']['channel']!='l2Book' or d['coin']!=coin or type(d['time']) is not int:raise ValueError('wrong market, channel or event clock')
    if len(d['levels'])!=2:raise ValueError('wrong side count')
    levels=[]
    for side in d['levels']:
        q=[]
        for x in side:
            n=x['n']
            if type(n) is not int or n<=0:raise ValueError('invalid order count')
            q.append((pos(x['px']),pos(x['sz']),n))
        levels.append(q)
    return t,d['time'],levels,row['ver_num']
def stats(x):
    if not x:return None
    a=sorted(x);return {'min':a[0],'p50':median(a),'p95':a[math.ceil(.95*len(a))-1],'p99':a[math.ceil(.99*len(a))-1],'max':a[-1]}
def qc(raw,coin,day):
    begin=outer_ns(datetime.strptime(day,'%Y%m%d').replace(hour=12).isoformat()+'.0')
    end=begin+3600*1_000_000_000
    n=0;bad=Counter();vers=Counter();sizes=[Counter(),Counter()];gap=[];outergap=[];diag=[];sp=[];prev_t=prev_e=None;seen={};same=conflicting=0;adequate=0;valid=0;outs_outer=outs_event=0;max_depth=0
    for line in raw.splitlines():
        n+=1
        try:t,e,levels,v=parse(line,coin)
        except Exception as ex:bad['parse:'+type(ex).__name__]+=1;continue
        vers[str(v)]+=1
        if not begin<=t<end:outs_outer+=1
        if not begin<=e*1_000_000<end:outs_event+=1
        if prev_t is not None:
            if t<=prev_t:bad['outer_nonincreasing']+=1
            else:outergap.append((t-prev_t)/1_000_000)
        if prev_e is not None:
            if e<prev_e:bad['event_regression']+=1
            elif e>prev_e:gap.append(e-prev_e)
        prev_t=t;prev_e=e
        # Hash the structured book only: repeated event clock may be same or inconsistent.
        bookhash=hashlib.sha256(repr(levels).encode()).hexdigest()
        if e in seen:
            if seen[e]==bookhash:same+=1
            else:conflicting+=1
        else:seen[e]=bookhash
        diag.append((t-e*1_000_000)/1_000_000)
        b,a=levels
        sizes[0][len(b)]+=1;sizes[1][len(a)]+=1
        if not b or not a:bad['empty_side']+=1;continue
        if any(x[0]<=y[0] for x,y in zip(b,b[1:])) or any(x[0]>=y[0] for x,y in zip(a,a[1:])):bad['unsorted_levels']+=1;continue
        if b[0][0]>=a[0][0]:bad['crossed_or_locked']+=1;continue
        valid+=1
        # No inference of fill or order eligibility; purely displayed top level notional.
        if min(b[0][0]*b[0][1],a[0][0]*a[0][1])>=10:adequate+=1
        sp.append(float(10000*(a[0][0]-b[0][0])/((a[0][0]+b[0][0])/2)))
    return {'day':day,'coin':coin,'rows':n,'valid_sorted_uncrossed':valid,'issues':dict(bad),'source_versions':dict(vers),'bid_ask_level_count':[dict(x) for x in sizes],'event_unique_ms':len(seen),'event_repeat_same_book':same,'event_repeat_conflicting_book':conflicting,'outer_outside_file_hour':outs_outer,'event_outside_file_hour':outs_event,'positive_event_gap_ms':stats(gap),'positive_outer_wall_gap_ms':stats(outergap),'projected_outer_minus_event_ms_unverified_zone':stats(diag),'spread_bp_snapshot_distribution':stats(sp),'both_top_level_notional_ge10_rows':adequate,'actual_historical_receipt_verified':False,'execution_inference':False}
def main():
    src=json.loads(Path('qc_acquisition_receipts.json').read_text());results=[];total=0
    for x in src:
        b=Path(x['day']+'_'+x['coin']+'.lz4').read_bytes()
        assert hashlib.sha256(b).hexdigest()==x['get_sha256'] and len(b)==x['bytes']
        raw=decode(b,100_000_000-total);total+=len(raw)
        assert hashlib.sha256(raw).hexdigest()==x['decompressed_sha256'] and len(raw)==x['decompressed_bytes']
        r=qc(raw,x['coin'],x['day']);results.append(r)
        print(json.dumps(r,separators=(',',':')))
    assert len(results)==6 and total<=100_000_000
    out={'prereg':'e8af0e6f7ef364d52df8faa17cdaec3ef10eaa6d','source_attribution':'AWS Public Blockchain Data accessed 2026-12-28 from https://registry.opendata.aws/aws-public-blockchain/; Hyperliquid origin; AWS Open Data Sponsorship Program §1.1(d), §1.2; see source rights note.','raw_sharing':False,'source_receipts':src,'decompressed_total':total,'results':results,'note':'Snapshot QC only. raw.data.time is millisecond event clock; outer time is unzoned nanosecond wall string, NOT verified historical receipt or UTC clock. File partition apparently outer wall time. No price path, return, actual fills, order eligibility, market-impact model or trade score. No user addresses.'}
    Path('hl_book_qc_20261228.json').write_text(json.dumps(out,indent=2)+'\n')
if __name__=='__main__':main()
