"""Synthetic paper hypothesis only; no data access and no executable trades."""
from dataclasses import dataclass
from math import isfinite
from statistics import mean

STEP=900
@dataclass(frozen=True)
class Bar:
    end:int
    o:float
    h:float
    l:float
    c:float
    received:int
    final:bool=True

def valid(b):
    return (type(b.end) is int and b.end%STEP==0 and type(b.received) is int
            and b.received>=b.end and b.final is True
            and all(type(v) in (int,float) and isfinite(v) and v>0
                    for v in (b.o,b.h,b.l,b.c))
            and b.l<=min(b.o,b.c)<=max(b.o,b.c)<=b.h)
def continuity(rows):
    return all(valid(b) for b in rows) and all(b.end-a.end==STEP for a,b in zip(rows,rows[1:]))
def tr(b,p):
    return max(b.h-b.l,abs(b.h-p.c),abs(b.l-p.c))
def span(rows):
    return max(x.h for x in rows)-min(x.l for x in rows)
def decision(rows,t,now):
    """Only prefix through t; returns status, never references outcome."""
    if t<128 or t>=len(rows): return 'missing_history'
    w=rows[t-128:t+1]
    if not continuity(w) or any(x.received>now for x in w):
        return 'unverified_history'
    baseline=mean(tr(w[i],w[i-1]) for i in range(1,97))
    a=mean(tr(w[i],w[i-1]) for i in range(97,121))
    regime=w[97:121]; box=w[121:127]; x,y=w[127:129]
    if not (a>0 and baseline>0 and a>=1.25*baseline
            and regime[-1].c-regime[0].c<=-2*a):
        return 'no_regime'
    width=span(box)
    if not (0<width<=2*a and width<=.60*span(regime[-6:])):
        return 'no_box'
    if not (x.c<x.o and y.c<y.o and x.c<box[-1].c and y.c<x.c
            and y.c<min(b.l for b in box)):
        return 'no_confirmation'
    return 'paper_candidate'
def markout(rows,t,now):
    """Idealized next-open marks, not actual executable fills."""
    if decision(rows,t,now)!='paper_candidate':
        return {'status':decision(rows,t,now)}
    if now!=rows[t].end or rows[t].received!=rows[t].end:
        return {'status':'unresolved_idealized_clock'}
    if len(rows)<=t+9 or not continuity(rows[t:t+10]):
        return {'status':'unresolved_outcome'}
    early=t+9
    for i in range(t+1,t+9):
        if rows[i].received!=rows[i].end:
            return {'status':'unresolved_idealized_clock'}
        if rows[i].c>rows[i].o:
            early=i+1
            break
    entry=rows[t+1].o
    def m(i):
        gross=10000*(entry-rows[i].o)/entry
        return {'exit_index':i,'gross_bp':gross,'net_bp':gross-14,'stress_bp':gross-28}
    return {'status':'synthetic_markout_only','entry_index':t+1,'green_exit':m(early),'time_exit':m(t+9)}
