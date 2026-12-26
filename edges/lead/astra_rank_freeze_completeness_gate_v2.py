"""Synthetic-only rank-completeness reference. Never loads archive inputs.
Conservative top-k blocker semantics for peer review, NOT a production ranker.
An externally reviewed candidate inventory must enumerate all claims; unresolved
identity continuity may affect known candidates, unlike an isolated unknown class.
A bound on one nominal ticker is NOT a bound on a possible merged identity.
"""
from decimal import Decimal
from datetime import date
import re
SHA=re.compile(r'[a-f0-9]{64}')
def dec(v):
    if isinstance(v,bool):raise ValueError('decimal numeric rather than boolean')
    x=Decimal(str(v))
    if not x.is_finite() or x<0:raise ValueError('nonnegative exact decimal required')
    return x
def days(v):
    if type(v) is not int or not 0<=v<=90:raise ValueError('days outside 90-day window')
    return v
def gate(reviewed,rows,top=50,min_days=30):
    """Inventory proof is a caller obligation. No inference that a hash is review.
    reviewed: status, manifest SHA, claim_ids, complete catalogue + approved review.
    rows: one per claim. Excluded/explicitly inactive cannot affect membership;
    bound-only unknown claims need independent identity proof and bound sources.
    Any unresolved continuity that could modify another candidate blocks globally.
    Returns selected only with sufficient coverage and only on synthetic fixtures.
    """
    if reviewed.get('state')!='approved_complete_candidate_inventory' or reviewed.get('catalogue_complete') is not True or reviewed.get('peer_reviewed') is not True or not SHA.fullmatch(reviewed.get('manifest_sha256','')):
        raise ValueError('reviewed complete inventory required')
    if type(top) is not int or top<1 or type(min_days) is not int or not 1<=min_days<=90:raise ValueError('bad top/day constraints')
    expected=reviewed['claim_ids'];provided=[r['claim_id'] for r in rows]
    if len(set(expected))!=len(expected) or len(set(provided))!=len(provided) or set(expected)!=set(provided):raise ValueError('inventory coverage mismatch')
    known=[];maybe=[];global_block=[];excluded=[];physical=[]
    for r in rows:
        i,s=r['claim_id'],r['symbol']
        if not isinstance(s,str) or not s or not r.get('inventory_source'):raise ValueError('missing inventory evidence')
        c=r['classification'];b=r['boundary']
        if c not in ('retain','exclude','unknown') or b not in ('active','explicit_zero','source_inactive_approved','unknown'):raise ValueError('unknown disposition vocabulary')
        # A known class exclusion with reviewed identity doesn't need boundary.
        # But unknown merger/overlap may alter other candidates even if old
        # alias no longer trades or is excluded: block the entire list.
        if r.get('identity_state')!='independent_or_resolved':
            global_block.append((i,'unresolved identity or cross-candidate continuity'));continue
        if not r.get('identity_proof'):raise ValueError('identity proof required')
        physical.append(s)
        if c=='exclude':
            if not r.get('class_proof'):raise ValueError('class exclusion proof absent')
            excluded.append((i,'excluded_class'));continue
        if b in ('explicit_zero','source_inactive_approved'):
            # Source-inactive must be a separate approved evidence decision,
            # never a conversion of archive HTTP404 or a present-day listing.
            if not r.get('boundary_proof'):raise ValueError('inactive boundary proof absent')
            excluded.append((i,'inactive_boundary'));continue
        if r.get('turnover_state')=='exact':
            q=dec(r['quote_turnover']);n=days(r['active_days'])
            if not r.get('turnover_proof'):raise ValueError('exact turnover proof required')
            if (q>0)!=(n>0):raise ValueError('count/turnover mismatch')
            if n<min_days:excluded.append((i,'too_few_verified_days'));continue
            if c=='retain' and b=='active':
                if not r.get('class_proof') or not r.get('boundary_proof'):raise ValueError('eligibility proof absent')
                known.append((i,s,q,n));continue
            maybe.append((i,s,q,n))
        elif r.get('turnover_state')=='bounded':
            if not r.get('upper_bound_proof'):raise ValueError('uncertain turnover lacks proven bound')
            q=dec(r['turnover_upper']);n=days(r['days_upper'])
            if q==0 or n<min_days:excluded.append((i,'bound_cannot_qualify'));continue
            maybe.append((i,s,q,n))
        else:
            global_block.append((i,'unbounded turnover uncertainty'))
    if len(physical)!=len(set(physical)):raise ValueError('same symbol has multiple independent/resolved claims')
    known.sort(key=lambda x:(-x[2],x[1]));chosen=known[:top]
    threshold=(-chosen[-1][2],chosen[-1][1]) if len(chosen)==top else None
    blocks=[x for x in maybe if threshold is None or (-x[2],x[1])<=threshold]
    # Unknown merely below full top-k threshold cannot change membership under
    # independent proof. This is NOT approval of exact ranks for omitted rows.
    return dict(state='blocked' if global_block or blocks else 'membership_proven_for_reviewed_inventory',
                selected=None if global_block or blocks else [x[0] for x in chosen],
                global_blockers=global_block,possible_threshold_blockers=[x[0] for x in blocks],
                below_threshold_uncertain=[x[0] for x in maybe if x not in blocks],excluded=excluded,
                exact_selected_count=len(chosen),synthetic_reference_only=True)
def fixtures():
    proof='synthetic';base=dict(inventory_source=proof,identity_state='independent_or_resolved',identity_proof=proof,
      classification='retain',class_proof=proof,boundary='active',boundary_proof=proof,turnover_state='exact',turnover_proof=proof,active_days=30)
    def r(i,q,s=None,**kw):return {**base,'claim_id':i,'symbol':s or i,'quote_turnover':str(q),**kw}
    def run(rs,**kw):
        m=dict(state='approved_complete_candidate_inventory',manifest_sha256='a'*64,catalogue_complete=True,peer_reviewed=True,claim_ids=[x['claim_id'] for x in rs])
        m.update(kw.pop('manifest',{}));return gate(m,rs,top=2,**kw)
    a,b=r('A',100),r('B',80)
    assert run([a,b])['selected']==['A','B']
    assert run([a,b,r('C',79,classification='unknown')])['selected']==['A','B']
    assert run([a,b,r('C',81,classification='unknown')])['state']=='blocked'
    assert run([a,b,r('C',80,classification='unknown')])['selected']==['A','B']
    assert run([a,b,r('C',80,'AA',classification='unknown')])['state']=='blocked'
    assert run([a,r('C',1,classification='unknown')])['state']=='blocked'
    assert run([a,b,r('C',999,classification='exclude')])['state']!='blocked'
    assert run([a,b,r('C',999,boundary='explicit_zero')])['state']!='blocked'
    assert run([a,b,r('C',999,active_days=29,boundary='unknown')])['state']!='blocked'
    assert run([a,b,r('C',1,identity_state='unresolved')])['state']=='blocked'
    assert run([a,b,r('C',1,boundary='explicit_zero',identity_state='unresolved')])['state']=='blocked'
    assert run([a,b,r('C',2,turnover_state='bounded',turnover_upper='60',days_upper=45,upper_bound_proof=proof)])['selected']==['A','B']
    assert run([a,b,r('C',2,turnover_state='bounded',turnover_upper='100',days_upper=45,upper_bound_proof=proof)])['state']=='blocked'
    assert run([a,b,r('C',2,turnover_state='unbounded')])['state']=='blocked'
    bad=[([a,b],{'manifest':{'claim_ids':['A','B','C']}}),([a,b],{'manifest':{'peer_reviewed':False}}),([a,b],{'manifest':{'peer_reviewed':'false'}}),([a,b],{'manifest':{'catalogue_complete':1}}),([a,b,r('C',1,'A')],{}),
         ([a,b,r('C',1,boundary='HTTP404')],{}),([a,b,r('C',1,boundary='explicit_zero',boundary_proof=None)],{}),
         ([a,b,r('C',1,turnover_state='bounded',turnover_upper='100',days_upper=45)],{}),([a,b,r('C',1,active_days=0)],{})]
    for rs,kw in bad:
        try:run(rs,**kw)
        except ValueError:pass
        else:raise AssertionError((rs,kw))
    print('PASS',14+len(bad),'synthetic completeness and uncertainty checks; no real candidates/ranking')
if __name__=='__main__':fixtures()
