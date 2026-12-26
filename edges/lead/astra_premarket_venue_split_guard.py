"""Synthetic, pre-score guard for exact 5m activity split on a venue transition.
This is a diagnostic utility only. No selection of policy or rank computation.
No prices/returns. A missing bar is not a zero. Do not use until venue policy reviewed.
"""
from datetime import datetime, timedelta, timezone
from decimal import Decimal

def utc(v):
    t=datetime.fromisoformat(v.replace('Z','+00:00')) if isinstance(v,str) else v
    if not isinstance(t,datetime) or t.tzinfo is None or t.utcoffset()!=timedelta(0) or t.second or t.microsecond or t.minute%5:raise ValueError('aligned UTC timestamp required')
    return t

def split(day,rows, pre_open,pre_end,spot_open,daily_count,daily_turnover):
    a,e,o=map(utc,(pre_open,pre_end,spot_open));d=utc(day+'T00:00:00Z')
    if not a<e<o:raise ValueError('ordered, distinct venue windows required')
    if type(daily_count) is not int or daily_count<0:raise ValueError('invalid daily count')
    daily_turnover=Decimal(daily_turnover)
    if not daily_turnover.is_finite() or daily_turnover<0:raise ValueError('invalid daily turnover')
    phases={k:{'trades':0,'turnover':Decimal(0),'positive_bars':0} for k in ('pre_market','regular_spot','unassigned')}
    seen=set();prev=None
    for r in rows:
        t=utc(r['open']);n=r['trades'];q=Decimal(r['turnover'])
        if not d<=t<d+timedelta(days=1) or t in seen or (prev is not None and t<prev):raise ValueError('date/ordering/duplicate')
        if type(n) is not int or n<0 or q<0 or not q.is_finite() or (n==0)!=(q==0):raise ValueError('count/turnover')
        seen.add(t);prev=t
        k='pre_market' if a<=t<e else 'regular_spot' if t>=o else 'unassigned'
        z=phases[k];z['trades']+=n;z['turnover']+=q;z['positive_bars']+=n>0
    if sum(v['trades'] for v in phases.values())!=daily_count or sum(v['turnover'] for v in phases.values())!=daily_turnover:raise ValueError('exact daily parity failed; unknown')
    if phases['unassigned']['trades']>0:raise ValueError('positive off-window activity; unresolved')
    for k in phases:phases[k]['positive_day']=int(phases[k]['trades']>0)
    return {'phases':phases,'any_venue_positive_day':int(daily_count>0),'regular_spot_positive_day':phases['regular_spot']['positive_day'],
            'missing_grid_slots':288-len(seen),'not_an_execution_or_historical_receipt_proof':True,'rank_allowed':False}

def fixture():
    day='2025-03-06';a='2025-02-28T10:00:00Z';e=day+'T09:00:00Z';o=day+'T16:00:00Z'
    def row(t,n,q):return {'open':day+'T'+t+':00Z','trades':n,'turnover':q}
    rows=[row('08:55',2,'9.50'),row('09:00',0,'0'),row('15:55',0,'0'),row('16:00',3,'11.25')]
    s=lambda r=rows,n=5,q='20.75',aa=a,ee=e,oo=o:split(day,r,aa,ee,oo,n,q)
    z=s();assert z['any_venue_positive_day']==1 and z['regular_spot_positive_day']==1
    assert z['phases']['pre_market']['trades']==2 and z['phases']['regular_spot']['trades']==3
    assert z['phases']['regular_spot']['turnover']==Decimal('11.25') and z['missing_grid_slots']==284
    assert z['rank_allowed'] is False
    assert s(rows[:2],2,'9.50')['regular_spot_positive_day']==0
    assert s(rows[2:],3,'11.25')['phases']['pre_market']['positive_day']==0
    assert s([],0,'0')['missing_grid_slots']==288
    assert s([],0,'0')['any_venue_positive_day']==0
    bad=[
      lambda:s(rows,6,'20.75'),lambda:s(rows,5,'20.76'),lambda:s(rows+[rows[-1]],8,'32.00'),lambda:s(list(reversed(rows))),
      lambda:s([rows[0],row('09:00',1,'1'),*rows[2:]],6,'21.75'),lambda:s([rows[0],row('15:55',1,'1'),rows[-1]],6,'21.75'),
      lambda:s([row('08:55',0,'9.5'),*rows[1:]],3,'20.75'),lambda:s([row('08:55',True,'9.5'),*rows[1:]],4,'20.75'),
      lambda:s(aa=e),lambda:s(oo=e),lambda:s([row('08:57',2,'9.50'),*rows[1:]]),
      lambda:s([row('08:55',2,'NaN'),*rows[1:]]),lambda:s([row('08:55',2,'-1'),*rows[1:]]),
      lambda:s([{'open':'2025-03-07T08:55:00Z','trades':2,'turnover':'9.5'}]+rows[1:])]
    for f in bad:
        try:f()
        except (ValueError,ArithmeticError):pass
        else:raise AssertionError('invalid case accepted')
    print('PASS 22 synthetic venue-split safeguards')
if __name__=='__main__':fixture()
