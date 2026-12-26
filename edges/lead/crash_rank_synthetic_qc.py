"""Synthetic-only point-in-time monthly rank QC. Does not read actual prices.
Eligibility inputs must be classified and provenance-verified before use.
An unknown boundary blocks only if it could alter the selected list.
"""
from collections import defaultdict
from datetime import date,timedelta
from decimal import Decimal


def rank(cutoff, rows, candidates, active, top=50, min_days=30):
    # rows: tuples economic identity, UTC date, archived USDT quote turnover, count
    # candidates: identity -> current symbol; only eligible classified identities
    # active: symbol -> first 00:00 5m status (True/False/None unknown)
    # current day must not enter the prior 90 completed-day sum
    start=cutoff-timedelta(days=90)
    totals=defaultdict(Decimal); days=defaultdict(set)
    for identity,day,q,n in rows:
        if identity not in candidates or not start<=day<cutoff:continue
        q=Decimal(q)
        if not q.is_finite() or q<0 or n<0:raise ValueError('invalid archive row')
        if n>0 and q>0:days[identity].add(day); totals[identity]+=q
        elif n>0 or q>0:raise ValueError('inconsistent real-trade field; investigate')
    assert len(set(candidates.values()))==len(candidates),'ambiguous identity mapping'
    eligible=sorted(((ident,candidates[ident],totals[ident],len(days[ident])) for ident in candidates if len(days[ident])>=min_days),key=lambda x:(-x[2],x[1]))
    chosen=[]; rejected=[]; blockers=[]
    for x in eligible:
        ident,symbol,total,n_days=x
        if len(chosen)>=top:break
        a=active.get(symbol)
        if a is None: blockers.append(x); continue
        if a is True:chosen.append(x)
        else:rejected.append(x)
    return {'status':'BLOCKED_UNKNOWN_BOUNDARY' if blockers else 'COMPLETE_INPUTS', 'selected':None if blockers else chosen,'unknown':blockers,'inactive':rejected,'eligible_count':len(eligible)}


def test():
    d=date(2022,5,1); n=0
    def check(value):
        nonlocal n
        assert value;n+=1
    # Two source aliases for A on the same day: sum turnover, count one day.
    # A=31 trading days, total 310+10; B=30 days, total 330; C=29 days but huge.
    # P is pegged and excluded by classification, not performance.
    rows=[]
    for name,days,q in [('a',31,'10'),('b',30,'11'),('c',29,'9999'),('p',40,'99999'),('low',30,'1')]:
        rows.extend((name,d-timedelta(days=i),q,1) for i in range(1,days+1))
    rows.append(('a',d-timedelta(days=1),'10',1))
    names={'a':'NEW_A','b':'B','c':'C','low':'LOW'}
    states={'NEW_A':True,'B':True,'C':True,'LOW':True}
    r=rank(d,rows,names,states,top=2)
    check(r['status']=='COMPLETE_INPUTS');check([x[1] for x in r['selected']]==['B','NEW_A']);check(r['selected'][1][2:]==(Decimal(320),31));check(r['eligible_count']==3)
    # A same-day future volume spike is ignored, also beyond 90-day cutoff.
    check(rank(d,rows+[('a',d,'9999999',10),('a',d-timedelta(days=91),'9999999',10)],names,states,2)==r)
    # Exact 90th prior day inside; zero-trade candle does not add active day.
    check(rank(d,rows+[('c',d-timedelta(days=90),'8',1)],names,states,2)['selected'][0][1]=='C')
    check(rank(d,rows+[('c',d-timedelta(days=90),'0',0)],names,states,2)==r)
    # A known inactive high-rank candidate is replaced by next eligible active.
    check([x[1] for x in rank(d,rows,names,{**states,'B':False},2)['selected']]==['NEW_A','LOW'])
    # Unknown high candidate is a blocker, not silently treated as inactive.
    blocked=rank(d,rows,names,{**states,'B':None},2);check(blocked['selected'] is None and blocked['unknown'][0][1]=='B')
    check(rank(d,rows,names,{**states,'LOW':None},2)==r)
    # Distinct new coin lacks inherited active days (no stitching from older symbol).
    check(rank(d,rows+[('new_fork',d-timedelta(days=1),'100000',100)],{**names,'new_fork':'FORK'},{**states,'FORK':True},2)==r)
    # Same-timestamp equal turnover ties deterministic lexicographic symbol (proposal).
    tie=[('x',d-timedelta(days=i),'1',1) for i in range(1,31)]+[('y',d-timedelta(days=i),'1',1) for i in range(1,31)]
    check(rank(d,tie,{'x':'ZZ','y':'AA'},{'ZZ':True,'AA':True},1)['selected'][0][1]=='AA')
    for bad in [('a',d-timedelta(days=1),'0',2),('a',d-timedelta(days=1),'100',0)]:
        try:rank(d,rows+[bad],names,states,2);raise AssertionError('inconsistent row passed')
        except ValueError:check(True)
    print('PASS',n,'synthetic rank QC assertions; no market prices or score read')

if __name__=='__main__':test()
