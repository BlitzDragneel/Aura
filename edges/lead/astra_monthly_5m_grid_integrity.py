"""Calendar-grid metadata audit only, before full rank/score.
Never inspect OHLC or construct price returns. A missing or malformed clock
is not an explicit zero-trade bar, and is not proof of a known trading halt.
"""
import argparse,calendar,csv,datetime as dt,hashlib,io,json,zipfile,collections
from pathlib import Path
UTC=dt.timezone.utc
STEP=300_000_000
def epoch(s):
    n=int(s)
    if 10**12<=n<10**14:return n*1000,1000
    if 10**15<=n<10**17:return n,1
    raise ValueError('unknown epoch scale')
def audit(rows,start,slots):
    regular={};offgrid=0;partial=0;seen=set();previous=None
    for row in rows:
        if not row or row[0] in ('open_time','opentime'):continue
        if len(row)!=12:raise ValueError('schema')
        t,unit=epoch(row[0]);cl,cu=epoch(row[6])
        if unit!=cu or not t<=cl<=t+2*STEP or not start<=t<start+slots*STEP:raise ValueError('clock')
        if t in seen or (previous is not None and t<=previous):raise ValueError('duplicate/order')
        seen.add(t);previous=t
        n=int(row[8])
        if n<0:raise ValueError('negative count')
        if (t-start)%STEP:offgrid+=1;continue
        k=(t-start)//STEP
        if cl!=t+STEP-unit:partial+=1;continue
        regular[k]=n
    good=sorted(regular);positive=[k for k in good if regular[k]>0]
    interior=sum(b-a-1 for a,b in zip(good,good[1:]))
    gap_runs=[(a+1,b-a-1) for a,b in zip(good,good[1:]) if b>a+1]
    leading=good[0] if good else slots
    trailing=slots-1-good[-1] if good else 0
    assert slots==len(good)+leading+trailing+interior
    pos_span_missing=(positive[-1]-positive[0]+1-sum(positive[0]<=k<=positive[-1] for k in good)) if positive else None
    return {'expected_grid_slots':slots,'standard_complete_grid_rows':len(good),'explicit_zero_standard_rows':sum(n==0 for n in regular.values()),'positive_standard_rows':len(positive),'offgrid_rows':offgrid,'grid_open_nonstandard_close_rows':partial,'leading_unproved_slots':leading,'trailing_unproved_slots':trailing,'interior_unproved_slots':interior,'positive_span_unproved_slots':pos_span_missing,'interior_gap_runs':len(gap_runs),'longest_interior_gap_slots':max((n for _,n in gap_runs),default=0),'first_standard_positive_index':positive[0] if positive else None,'last_standard_positive_index':positive[-1] if positive else None}
def test():
    start=1_540_000_000_000_000
    def row(k,n=1,shift=0,short=0):
        t=start+k*STEP+shift;cl=t+STEP-1000-short
        x=['']*12;x[0]=str(t//1000);x[6]=str(cl//1000);x[8]=str(n);return x
    a=audit([row(0),row(1,0),row(2)],start,3);assert a['explicit_zero_standard_rows']==1 and a['interior_unproved_slots']==0
    a=audit([row(0),row(1,shift=1000),row(3,short=1000),row(4)],start,5);assert a['offgrid_rows']==1 and a['grid_open_nonstandard_close_rows']==1 and a['interior_unproved_slots']==3
    a=audit([row(1),row(3)],start,5);assert a['leading_unproved_slots']==1 and a['trailing_unproved_slots']==1 and a['positive_span_unproved_slots']==1
    a=audit([],start,5);assert a['leading_unproved_slots']==5 and a['positive_span_unproved_slots'] is None
    try:audit([row(0),row(0)],start,3)
    except ValueError:pass
    else:raise AssertionError('duplicate accepted')
    print('5 synthetic grid integrity tests passed')
def run():
    cache=Path('monthly_5m_private_v4');out=[]
    for source in sorted(cache.glob('*.json')):
        r=json.loads(source.read_text())
        if not r.get('archive_integrity_verified') or r.get('state') not in ('active','inactive_zero_trade','unknown_missing_first_candle'):continue
        path=source.with_suffix('.zip');raw=path.read_bytes();assert hashlib.sha256(raw).hexdigest()==r['archive_sha256']
        day=dt.date.fromisoformat(r['month']+'-01');start=int(dt.datetime.combine(day,dt.time(),tzinfo=UTC).timestamp())*1000000
        n=calendar.monthrange(day.year,day.month)[1]*288
        with zipfile.ZipFile(io.BytesIO(raw)) as z:
            name=f"{r['symbol']}-5m-{r['month']}.csv";assert z.namelist()==[name]
            assert z.getinfo(name).file_size<=60_000_000
            a=audit(csv.reader(io.TextIOWrapper(z.open(name))),start,n)
        assert a['offgrid_rows']==r['offgrid_rows']
        assert a['standard_complete_grid_rows']+a['offgrid_rows']+a['grid_open_nonstandard_close_rows']==r['month_candles']
        out.append({'symbol':r['symbol'],'month':r['month'],'archive_sha256':r['archive_sha256'],**a})
    fields=['expected_grid_slots','standard_complete_grid_rows','explicit_zero_standard_rows','positive_standard_rows','offgrid_rows','grid_open_nonstandard_close_rows','leading_unproved_slots','trailing_unproved_slots','interior_unproved_slots','interior_gap_runs']
    result={'state':'pre-score clock/count metadata only, no OHLC, no price outcomes; unproved slots are not zero trade or proved halt','checked_utc':dt.datetime.now(UTC).isoformat(),'files':len(out),'summed':{f:sum(r[f] for r in out) for f in fields},'files_with_interior_unproved_slots':sum(r['interior_unproved_slots']>0 for r in out),'files_with_leading_or_trailing_unproved_slots':sum(r['leading_unproved_slots']+r['trailing_unproved_slots']>0 for r in out),'files_with_explicit_zero_standard_rows':sum(r['explicit_zero_standard_rows']>0 for r in out),'records':out}
    Path('monthly_5m_grid_integrity.json').write_text(json.dumps(result,indent=2)+'\n')
    print({k:v for k,v in result.items() if k!='records'})
if __name__=='__main__':
    p=argparse.ArgumentParser();p.add_argument('--self-test',action='store_true');a=p.parse_args();test() if a.self_test else run()
