"""Offline proposed paper-settlement classification. Not called by production.

No network or broker calls, no state mutation, no prices other than caller's
synthetic frame. Original closes remain unchanged. OHLC time is a completed
bar observation, not proof of exact intrabar execution.
"""
from dataclasses import dataclass
import math
import pandas as pd

STEPS={'5m':300,'15m':900,'1h':3600,'3h':10800,'4h':14400,'1d':86400}

@dataclass(frozen=True)
class Verdict:
    status:str
    reason:str
    price:float|None=None
    observed_bar_close:str|None=None
    checked_at:str|None=None

def stamp(v):
    x=pd.Timestamp(v)
    if pd.isna(x) or x.tzinfo is None: raise ValueError('clock missing timezone')
    return x.tz_convert('UTC')

def positive(x):
    try: return not isinstance(x,bool) and math.isfinite(float(x)) and float(x)>0
    except (ValueError,TypeError,OverflowError): return False

def bar_ok(r):
    return (all(positive(getattr(r,k)) for k in ('o','h','l','c'))
            and float(r.l)<=min(float(r.o),float(r.c))<=max(float(r.o),float(r.c))<=float(r.h))

def decide(position,frame,checked_at):
    """Conservative no-hindsight decision on a caller-provided paper frame."""
    try:
        now=stamp(checked_at); step=pd.Timedelta(seconds=STEPS[position['tf']])
        entry_bar=stamp(position['entry_bar']); due=stamp(position['exit_due'])
        entry_kind=position['entry_kind']; side=position['side']; stop=position.get('stop_price')
        def v(status,reason,price=None,close=None):
            return Verdict(status,reason,price,None if close is None else close.isoformat(),now.isoformat())
        if (entry_kind not in ('market','limit') or side not in ('long','short')
            or not positive(position.get('entry')) or (stop is not None and not positive(stop))
            or entry_bar.value%step.value or due.value%step.value
            or due<=entry_bar+step):
            return v('unresolved','invalid_position')
        first=entry_bar if entry_kind=='limit' else entry_bar+step
        end=min(now,due)
        if end<first+step:
            return v('open','awaiting_completed_bar')
        if frame is None or not isinstance(frame.index,pd.DatetimeIndex) or frame.index.tz is None:
            return v('unresolved','missing_frame')
        if not {'o','h','l','c'}<=set(frame.columns):
            return v('unresolved','missing_columns')
        # Do not reject future rows for a past classification. Limit the slice first.
        # Duplicate, invalid or missing required bars cannot be silently skipped.
        d=frame.loc[(frame.index>=first)&(frame.index+step<=end)]
        if stop is not None:
            stop=float(stop)
            for t in pd.date_range(first,end-step,freq=step):
                rows=d.loc[d.index==t]
                if len(rows)!=1:
                    return v('unresolved','missing_or_duplicate_stop_bar',close=t+step)
                r=rows.iloc[0]
                if not bar_ok(r): return v('unresolved','invalid_stop_bar',close=t+step)
                if (side=='long' and r.l<=stop) or (side=='short' and r.h>=stop):
                    # A limit fill and stop in one OHLC bar do not establish sequence.
                    if entry_kind=='limit' and t==entry_bar:
                        return v('unresolved','limit_fill_stop_same_bar_ambiguous',close=t+step)
                    # For market entries, the first post-entry bar can gap too.
                    gap=(side=='long' and r.o<stop) or (side=='short' and r.o>stop)
                    return v('modeled_close','stop_gap' if gap else 'stop',float(r.o if gap else stop),t+step)
        if now<due:
            return v('open','not_due')
        xb=due-step
        rows=d.loc[d.index==xb]
        if len(rows)!=1:
            return v('unresolved','missing_or_duplicate_timeout_bar',close=due)
        r=rows.iloc[0]
        if not bar_ok(r): return v('unresolved','invalid_timeout_bar',close=due)
        return v('modeled_close','time',float(r.c),due)
    except (KeyError,ValueError,TypeError,OverflowError,AttributeError):
        return Verdict('unresolved','invalid_input')
