"""Pre-rank identity mapping compiler, synthetic-only.
An identity is a time-bounded asset incarnation, not a symbol. A reviewed
fixed-ratio edge may join historical turnover only once both activation
and independently supported public-known time precede the rank cutoff.
No implicit continuity, historical date inferred from future sources, or
claim that an archive record establishes executable credit.
"""
from datetime import date,datetime,timedelta,timezone
from decimal import Decimal
UTC=timezone.utc
def stamp(s):
    if not isinstance(s,str):raise ValueError('missing timestamp')
    x=datetime.fromisoformat(s.replace('Z','+00:00'))
    if x.tzinfo is None:raise ValueError('timezone missing')
    return x.astimezone(UTC)
def midnight(d):return datetime.combine(d,datetime.min.time(),UTC)
def seen(s,cutoff):
    if s.get('review_state')!='approved' or not s.get('source') or not s.get('source_semantics_verified'):raise ValueError('unreviewed evidence')
    return stamp(s['known_at'])<=cutoff
def compile_mapping(cutoff_day,segments,edges,keys):
    cut=midnight(cutoff_day); start=cut-timedelta(days=90)
    seg={}
    for s in segments:
        k=s['segment_id'];a=stamp(s['from_utc']);b=stamp(s['until_utc']) if s.get('until_utc') else None
        if k in seg or not k or not s['symbol'] or not (b is None or a<b):raise ValueError('bad segment')
        if s['class_status'] not in ('retain','exclude','pending'):raise ValueError('bad class')
        seg[k]=(s,a,b)
    parent={k:k for k in seg}
    def root(k):
        while parent[k]!=k:k=parent[k]
        return k
    handled=set(); joins=[]; outgoing=set(); incoming=set()
    for e in sorted(edges,key=lambda e:stamp(e['activated_utc'])):
        a,b=e['from_segment'],e['to_segment']
        if a not in seg or b not in seg or a==b or (a,b) in handled:raise ValueError('bad edge')
        handled.add((a,b)); act=stamp(e['activated_utc'])
        if act>cut:continue
        if not seen(e,cut):raise ValueError('edge not public-known at cutoff')
        typ=e['kind']
        if typ not in ('fixed_conversion','reset','absorption_no_join','pair_relist_no_unit_change'):raise ValueError('unknown edge policy')
        if typ=='absorption_no_join':
            if not (seg[b][1]<=act and (seg[b][2] is None or act<seg[b][2])):raise ValueError('absorbing asset not active at event')
        elif seg[b][1]!=act:raise ValueError('edge activation differs from target segment')
        if typ in ('fixed_conversion','pair_relist_no_unit_change'):
            sa,sb=seg[a],seg[b]
            if sa[2] is None or sa[2]>sb[1]:raise ValueError('continuity edge overlaps active segments')
            if not e.get('ratio_proof'):raise ValueError('ratio proof missing')
            try:r=Decimal(str(e['new_per_old']))
            except Exception:raise ValueError('invalid ratio')
            if not r.is_finite() or r<=0 or (typ=='pair_relist_no_unit_change' and r!=1):raise ValueError('invalid ratio')
            ra,rb=root(a),root(b)
            if ra==rb:raise ValueError('cyclic identity edge')
            if b in incoming or a in outgoing:raise ValueError('branching continuity chain')
            incoming.add(b);outgoing.add(a);parent[rb]=ra;joins.append(e)
    out={}
    for sym,d in keys:
        if not start.date()<=d<cutoff_day:continue
        lo,hi=midnight(d),midnight(d+timedelta(days=1))
        candidates=[(k,s,a,b) for k,(s,a,b) in seg.items() if s['symbol']==sym and a<hi and (b is None or b>lo)]
        if len(candidates)!=1:raise ValueError('unknown or intraday ambiguous identity; require exact split proof')
        k,s,a,b=candidates[0]
        if not seen(s,cut) or s['class_status']=='pending':raise ValueError('class/segment not known at cutoff')
        chain=[e for e in joins if root(e['from_segment'])==root(k)]
        known=max([stamp(s['known_at'])]+[stamp(e['known_at']) for e in chain]);proofs=sorted(set(e['source'] for e in chain))
        out[(sym,d)]={'identity':root(k),'status':s['class_status'],'known_at':known.isoformat(),'continuity':'fixed_conversion' if chain else 'identity','continuity_proof':proofs or None}
    return out
def fixtures():
    def s(k,symbol,fr,until=None,known='2024-01-01T00:00:00Z',status='retain'):
        return dict(segment_id=k,symbol=symbol,from_utc=fr,until_utc=until,known_at=known,class_status=status,review_state='approved',source='synthetic',source_semantics_verified=True)
    def e(a,b,when,kind='fixed_conversion',known='2024-01-10T00:00:00Z',ratio='1'):
        return dict(from_segment=a,to_segment=b,activated_utc=when,known_at=known,review_state='approved',source='synthetic',source_semantics_verified=True,kind=kind,ratio_proof='synthetic',new_per_old=ratio)
    f='2024-01-20T00:00:00Z'; o=s('old','OLDUSDT','2023-01-01T00:00:00Z',f);n=s('new','NEWUSDT',f)
    key=[('OLDUSDT',date(2024,1,19)),('NEWUSDT',date(2024,1,20))]
    cut=date(2024,2,1);edge=e('old','new',f)
    def run(ss=[o,n],es=[edge],ks=key,c=cut):return compile_mapping(c,ss,es,ks)
    assert [x['identity'] for x in run().values()]==['old','old']
    assert [x['identity'] for x in run(es=[{**edge,'kind':'reset'}]).values()]==['old','new']
    assert [x['identity'] for x in run(es=[{**edge,'kind':'absorption_no_join'}]).values()]==['old','new']
    assert list(run(c=date(2024,1,20)).values())[0]['identity']=='old'
    assert run(ss=[o,{**n,'class_status':'exclude'}],es=[])[key[1]]['status']=='exclude'
    assert all(x['continuity']=='fixed_conversion' and x['continuity_proof'] for x in run().values())
    assert all(x['known_at'].startswith('2024-01-10') for x in run().values())
    # Absorption into an already-active ticker never joins turnover.
    assert [x['identity'] for x in run(ss=[o,{**n,'from_utc':'2023-01-01T00:00:00Z'}],es=[{**edge,'kind':'absorption_no_join'}]).values()]==['old','new']
    # Same ticker, new unrelated incarnation, no inherited turnover.
    same={**n,'symbol':'OLDUSDT'}
    assert run(ss=[o,same],es=[{**edge,'kind':'reset'}],ks=[key[0],('OLDUSDT',key[1][1])])[('OLDUSDT',key[1][1])]['identity']=='new'
    cases=[dict(es=[{**edge,'known_at':'2024-02-01T00:00:01Z'}]),dict(es=[{**edge,'review_state':'draft'}]),dict(es=[{**edge,'source_semantics_verified':False}]),dict(es=[{**edge,'new_per_old':'NaN'}]),dict(es=[{**edge,'ratio_proof':''}]),dict(es=[{**edge,'kind':'invented'}]),dict(ss=[{**o,'until_utc':'2024-01-21T00:00:00Z'},n]),dict(ss=[o,{**n,'class_status':'pending'}]),dict(ss=[o,{**n,'known_at':'2024-02-03T00:00:00Z'}]),dict(ks=[('MISSINGUSDT',key[0][1])]),dict(ss=[o,o,n]),dict(ss=[{**o,'until_utc':'2024-01-20T12:00:00Z'},{**same,'from_utc':'2024-01-20T12:00:00Z'}],es=[],ks=[('OLDUSDT',key[1][1])])]
    for kw in cases:
        try:run(**kw)
        except ValueError:pass
        else:raise AssertionError(kw)
    print('PASS',9+len(cases),'synthetic identity mapping assertions; no real mapping generated')
if __name__=='__main__':fixtures()
