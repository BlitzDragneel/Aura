"""Pre-rank provenance guard. Synthetic fixtures only in current stage.
Never derives identity mapping from prices; mapping must be reviewed as of cutoff.
Use one exact archived symbol/day; multiple aliases on one day only if explicitly
proved non-overlapping trading intervals and fixed-conversion identity mapping.
"""
from collections import defaultdict
from datetime import date,datetime,timedelta,timezone
from decimal import Decimal
import re
from crash_rank_synthetic_qc import rank
UTC=timezone.utc
def iso(t):
    if not isinstance(t,str):raise ValueError('timestamp must be string')
    x=datetime.fromisoformat(t.replace('Z','+00:00'))
    if x.tzinfo is None:raise ValueError('timezone missing')
    return x.astimezone(UTC)
def positive_mapping_keys(cutoff,rows):
    """Candidate keys for compile_mapping; normalize must still validate ALL rows.
    No filtering of source evidence before normalize, including invalid zeros.
    """
    cut=cutoff-timedelta(days=90);out=[]
    for r in rows:
        d=date.fromisoformat(r['day'])
        if cut<=d<cutoff and not (type(r['trade_count']) is int and r['trade_count']==0 and Decimal(r['quote_turnover']).is_finite() and Decimal(r['quote_turnover'])==0):
            out.append((r['symbol'],d))
    return out
def normalize(cutoff, rows, symbol_map):
    """rows contain source key, digest, symbol, UTC day, q/n, optional bounded
    interval + interval-proof reference; symbol_map maps (symbol, UTC day) to identity and
    known-at timestamp for this month. Unknown/pending classification stays
    explicit before calling this guard. This does not build membership."""
    cutoff_utc=datetime.combine(cutoff,datetime.min.time(),UTC)
    start=cutoff-timedelta(days=90);groups=defaultdict(list); seen=set()
    for r in rows:
        d=date.fromisoformat(r['day'])
        if not start<=d<cutoff:continue
        sym=r['symbol']; key=(sym,d)
        if key in seen:raise ValueError('duplicate canonical symbol/day')
        seen.add(key)
        if not re.fullmatch(r'[0-9a-f]{64}',r['sha256']):raise ValueError('missing canonical checksum')
        # Expected pinned source path; not an arbitrary external API row.
        expected=f'data/spot/monthly/klines/{sym}/1d/{sym}-1d-{d:%Y-%m}.zip'
        if r['source_key']!=expected:raise ValueError('source key mismatch')
        v=Decimal(r['quote_turnover']);n=r['trade_count']
        if type(n) is not int or n<0 or not v.is_finite() or v<0 or (n>0)!=(v>0):raise ValueError('trade-count/turnover mismatch')
        # Exact canonical zero/zero rows add neither turnover nor positive day.
        # They may be archived AFTER spot halt; don't assign them to an old
        # identity or infer closure/eligibility. Every positive row still
        # requires an approved point-in-time mapping.
        if n==0:continue
        m=symbol_map.get((sym,d))
        if m is None:raise ValueError('unknown identity mapping')
        if iso(m['known_at'])>cutoff_utc:raise ValueError('identity event not known at cutoff')
        if m['status'] not in ('retain','exclude'):raise ValueError('class not resolved')
        if m['status']=='exclude':continue
        if not isinstance(m['identity'],str) or not m['identity']:raise ValueError('identity invalid')
        groups[(m['identity'],d)].append((r,m,v,n))
    norm=[]
    for (ident,d),g in sorted(groups.items()):
        positive=[x for x in g if x[3]>0]
        if len(positive)>1:
            intervals=[]
            for r,m,v,n in positive:
                if m.get('continuity')!='fixed_conversion' or not r.get('interval_proof') or not m.get('continuity_proof'):raise ValueError('same-day alias overlap not proved')
                a,b=iso(r['trading_start']),iso(r['trading_end_exclusive'])
                day=datetime.combine(d,datetime.min.time(),UTC)
                if not day<=a<b<=day+timedelta(days=1):raise ValueError('invalid interval')
                intervals.append((a,b))
            intervals.sort()
            if any(b[0]<a[1] for a,b in zip(intervals,intervals[1:])):raise ValueError('overlapping alias trading intervals')
        norm.append((ident,d,sum((x[2] for x in g),Decimal(0)),sum(x[3] for x in g)))
    return norm
def fixtures():
    d=date(2024,2,1); day='2024-01-31'; sha='a'*64
    def row(sym='OLDUSDT',q='100',n=2,**kw):
        return dict(symbol=sym,day=day,source_key=f'data/spot/monthly/klines/{sym}/1d/{sym}-1d-2024-01.zip',sha256=sha,quote_turnover=q,trade_count=n,**kw)
    def m(id='a',known='2024-01-30T00:00:00Z',status='retain',**kw):
        return dict(identity=id,known_at=known,status=status,**kw)
    a=row();mapping={'OLDUSDT':m(),'NEWUSDT':m()}
    def daymap(mp):return {(sym,date.fromisoformat(day)):val for sym,val in mp.items()}
    def norm(rs,mp):return normalize(d,rs,daymap(mp))
    count=0
    def ck(v):
        nonlocal count
        assert v;count+=1
    def fail(rs,mp):
        nonlocal count
        try:norm(rs,mp)
        except ValueError:count+=1
        else:raise AssertionError('expected fail')
    ck(norm([a],mapping)==[('a',date(2024,1,31),Decimal(100),2)])
    fail([a,a],mapping)
    fail([a,{**a,'quote_turnover':'200'}],mapping)
    fail([a],{'OLDUSDT':m(known='2024-02-01T00:00:01Z')})
    fail([a],{'OLDUSDT':m(status='pending')})
    fail([{**a,'source_key':'other'}],mapping)
    fail([{**a,'sha256':'x'}],mapping)
    fail([row(n=True)],mapping)
    fail([row(q='0')],mapping)
    fail([row(q='NaN')],mapping)
    fail([a,row('NEWUSDT')],mapping)
    ck(norm([a,row('NEWUSDT')],{'OLDUSDT':m('a'),'NEWUSDT':m('b')})==[('a',date(2024,1,31),Decimal(100),2),('b',date(2024,1,31),Decimal(100),2)])
    mp={x:m(continuity='fixed_conversion',continuity_proof='synthetic notice') for x in mapping}
    aa=row(trading_start=day+'T00:00:00Z',trading_end_exclusive=day+'T08:00:00Z',interval_proof='synthetic clock')
    bb=row('NEWUSDT',trading_start=day+'T12:00:00Z',trading_end_exclusive='2024-02-01T00:00:00Z',interval_proof='synthetic clock')
    ck(norm([aa,bb],mp)==[('a',date(2024,1,31),Decimal(200),4)])
    fail([aa,{**bb,'trading_start':day+'T07:59:59Z'}],mp)
    fail([aa,{**bb,'interval_proof':''}],mp)
    ck(norm([a,{**a,'day':'2024-02-01','quote_turnover':'999999'}],mapping)==norm([a],mapping))
    ck(norm([a],{'OLDUSDT':m(status='exclude')})==[])
    ck(rank(d,norm([aa,bb],mp),{'a':'NEWUSDT'},{'NEWUSDT':True},top=1,min_days=1)['selected'][0][2:]==(Decimal(200),1))
    # Same ticker reused by an unrelated relaunch: no old turnover can leak
    # into the new economic identity. Daily mapping is mandatory, not ticker.
    oldday='2024-01-20';oldrow={**a,'day':oldday}
    dated={('OLDUSDT',date.fromisoformat(oldday)):m('old-luna'),('OLDUSDT',date.fromisoformat(day)):m('new-luna')}
    ck(normalize(d,[oldrow,a],dated)==[('new-luna',date.fromisoformat(day),Decimal(100),2),('old-luna',date.fromisoformat(oldday),Decimal(100),2)])
    rr=rank(d,normalize(d,[oldrow,a],dated),{'new-luna':'OLDUSDT'},{'OLDUSDT':True},top=1,min_days=1)
    ck(rr['selected'][0][2:]==(Decimal(100),1))
    # Exact zero/zero post-halt daily row cannot create active day or force
    # an invented segment. Still reject duplicate, invalid checksum and bad count.
    zero=row('HALTEDUSDT',q='0E-8',n=0)
    ck(positive_mapping_keys(d,[a,zero])==[('OLDUSDT',date.fromisoformat(day))])
    ck(positive_mapping_keys(d,[row('HALTEDUSDT',q='1',n=0)])==[('HALTEDUSDT',date.fromisoformat(day))])
    ck(norm([zero],{})==[])
    ck(norm([a,zero],mapping)==norm([a],mapping))
    fail([zero,zero],{})
    fail([{**zero,'sha256':'bad'}],{})
    fail([{**zero,'source_key':'wrong'}],{})
    fail([row('HALTEDUSDT',q='1',n=0)],{})
    fail([row('HALTEDUSDT',q='0',n=1)],{})
    fail([row('HALTEDUSDT',q='1',n=1)],{})
    print('PASS',count,'synthetic provenance assertions; no archive price/rank or score read')
if __name__=='__main__':fixtures()
