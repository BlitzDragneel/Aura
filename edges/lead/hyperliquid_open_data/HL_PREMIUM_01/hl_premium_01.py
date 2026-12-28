"""HL-PREMIUM-01, prereg 0bff64dd148b4367cd4462f2cd304d553e8a25ad. Offline paper study."""
import csv,io,math,json
from datetime import datetime,timezone
from collections import Counter
from bisect import bisect_left
from statistics import mean
from hl_l2_01 import parse_book_rows,base_ns,NS,MS,tstat,positive
PREREG='0bff64dd148b4367cd4462f2cd304d553e8a25ad'
COINS=('BTC','ETH'); MINUTES=(10,35)
FIELDS=['time','coin','funding','open_interest','prev_day_px','day_ntl_vlm','premium','oracle_px','mark_px','mid_px','impact_bid_px','impact_ask_px']
def roster():
    dates=[f'{y}{m:02d}{d:02d}' for y in (2024,2025,2026) for m in range(1,12 if y==2026 else 13) for d in (5,19)]
    return [(d,(i%3)*8) for i,d in enumerate(dates)]
def context(raw,day,hour):
    reader=csv.DictReader(io.StringIO(raw.decode('utf-8')))
    if reader.fieldnames!=FIELDS: raise ValueError('context_header')
    needed={datetime.fromtimestamp((base_ns(day,hour)//NS)+60*(m-k),timezone.utc).strftime('%Y-%m-%dT%H:%M:%SZ') for m in MINUTES for k in (4,3)}
    x={c:{} for c in COINS};duplicates={c:set() for c in COINS}
    for r in reader:
        if r.get('coin') not in x or r.get('time') not in needed:continue
        c,t=r['coin'],r['time']
        if t in x[c]: duplicates[c].add(t);continue
        try:x[c][t]=10000*math.log(positive(r['mark_px'])/positive(r['oracle_px']))
        except (ValueError,TypeError,ArithmeticError):x[c][t]=None
    for c in COINS:
        for t in duplicates[c]:x[c][t]=None
    return x
def status(minute,s,reason=None):return {'minute':minute,'status':s,**({'reason':reason} if reason else {})}
def prices(b):return (b.bid+b.ask)/2
def pnl(en,ex,side,slip):
    ep=en.ask if side==1 else en.bid;xp=ex.bid if side==1 else ex.ask
    ep*=1+side*slip/10000;xp*=1-side*slip/10000
    q=100/prices(en)
    return q*(side*(xp-ep)-.00045*(ep+xp))*100
def first(books,events,T):
    i=bisect_left(events,T+15*NS)
    return books[i] if i<len(events) and events[i]<=T+45*NS else None
def slot(ctx,books,events,T,m):
    times=[datetime.fromtimestamp(T//NS-k*60,timezone.utc).strftime('%Y-%m-%dT%H:%M:%SZ') for k in (4,3)]
    vals=[ctx.get(t) for t in times]
    if any(v is None or not math.isfinite(v) for v in vals):return status(m,'missing_context','exact_context_absent_invalid_duplicate')
    side=-1 if min(vals)>=20 else 1 if max(vals)<=-20 else 0
    if not side:return status(m,'neutral')
    rec={'minute':m,'side':side,'signal_premium_bp':vals}
    en=first(books,events,T)
    if en is None:return {**rec,'status':'nonentry','reason':'missing_entry_quote_window'}
    q=100/prices(en)
    rec['entry_offset_ms']=(en.event-T)//MS
    if not en.clock_ok or min(en.bid_size,en.ask_size)<q:return {**rec,'status':'nonentry','reason':'first_entry_clock_or_depth'}
    ex=first(books,events,T+900*NS)
    if ex is None:return {**rec,'status':'unresolved','reason':'missing_exit_quote_window'}
    rec['exit_offset_ms']=(ex.event-T)//MS
    if not ex.clock_ok or min(ex.bid_size,ex.ask_size)<q:return {**rec,'status':'unresolved','reason':'first_exit_clock_or_depth'}
    ep=en.ask if side==1 else en.bid;xp=ex.bid if side==1 else ex.ask
    act=pnl(en,ex,side,2)
    return {**rec,'status':'scored','gross_bp':side*(xp-ep)*q*100,'mid_bp':side*(prices(ex)-prices(en))*q*100,'net_bp':act,'stress_bp':pnl(en,ex,side,5.5),'random_bp':(act+pnl(en,ex,-side,2))/2}
def evaluate(ctx,raw,day,hour,coin):
    books,qc=parse_book_rows(raw,day,hour,coin);events=[x.event for x in books]
    return {'coin':coin,'qc':qc,'slots':[slot(ctx,books,events,base_ns(day,hour)+m*60*NS,m) for m in MINUTES]}
def fail(coin,reason,state='missing_file'):
    return {'coin':coin,'slots':[status(m,state,reason) for m in MINUTES]}
def aggregate(rows):
    if len(rows)!=70 or [(x['day'],x['hour']) for x in sorted(rows,key=lambda x:x['day'])]!=roster():raise ValueError('roster_not_complete')
    records=[]
    for row in rows:
        if sorted(x['coin'] for x in row['coins'])!=list(COINS):raise ValueError('wrong_coin_roster')
        for coin in row['coins']:
            if sorted(s['minute'] for s in coin['slots'])!=list(MINUTES):raise ValueError('wrong_slot_roster')
            records.extend(dict(s,day=row['day'],coin=coin['coin']) for s in coin['slots'])
    def breakdown(s):
        a=[r for r in s if r['status']=='scored'];counts=Counter(r['status'] for r in s)
        return {'n_slots':len(s),'statuses':dict(counts),'eligible_coverage':sum(counts[k] for k in ('neutral','scored'))/len(s),'n_scored':len(a),'wins':sum(r['net_bp']>0 for r in a),**{k:mean(r[k] for r in a) if a else None for k in ('gross_bp','mid_bp','net_bp','stress_bp','random_bp')}}
    days=[]
    for d,_ in roster():
        s=[r for r in records if r['day']==d];a=[r for r in s if r['status']=='scored']
        # nonentry is real no position, but failed qualified window blocks source completeness.
        complete=all(r['status'] in ('neutral','scored') for r in s)
        days.append({'day':d,'complete':complete,'qualified':sum(r.get('side',0)!=0 for r in s),'filled':len(a),'net_sum_bp':sum(r['net_bp'] for r in a),'delta_sum_bp':sum(r['net_bp']-r['random_bp'] for r in a),'stress_sum_bp':sum(r['stress_bp'] for r in a),'statuses':dict(Counter(r['status'] for r in s))})
    complete=[d for d in days if d['complete']];active=[d for d in complete if d['qualified']]
    ys={y:breakdown([r for r in records if r['day'].startswith(y)]) for y in ('2024','2025','2026')}
    assets={c:breakdown([r for r in records if r['coin']==c]) for c in COINS}
    total=breakdown(records);a=[d['net_sum_bp'] for d in active];b=[d['delta_sum_bp'] for d in active];stress=[d['stress_sum_bp'] for d in active]
    trimmed=sorted(a,reverse=True)[2:]
    def ge(x,threshold):return x is not None and x>=threshold
    gates={'coverage_by_year':all(v['eligible_coverage']>=.9 for v in ys.values()),'no_unresolved':total['statuses'].get('unresolved',0)==0,'min100_fills':total['n_scored']>=100,'min25_active_days':len(active)>=25,'min10_active_days_each_year':all(sum(d['day'].startswith(y) for d in active)>=10 for y in ys),'positive_net_all_year_asset':all(v['net_bp'] is not None and v['net_bp']>0 for v in [*ys.values(),*assets.values()]),'active_date_t':ge(tstat(a),2.5),'stress_positive':bool(stress and mean(stress)>0),'drop_best_two':bool(trimmed and mean(trimmed)>0),'random_delta_t':ge(tstat(b),2.5)}
    unresolved=total['statuses'].get('unresolved',0)
    net=sum(r.get('net_bp',0) for r in records);denom=total['n_scored']+unresolved
    return {'prereg':PREREG,'overall':total,'years':ys,'assets':assets,'days':days,'complete_days':len(complete),'active_complete_days':len(active),'no_signal_complete_days':len(complete)-len(active),'active_date_mean_sum_bp':mean(a) if a else None,'active_date_t':tstat(a),'active_random_delta_t':tstat(b),'active_stress_mean_sum_bp':mean(stress) if stress else None,'all_complete_date_mean_sum_bp':mean(d['net_sum_bp'] for d in complete) if complete else None,'trimmed_mean_sum_bp':mean(trimmed) if trimmed else None,'unresolved_minus500_scenario_mean_bp':(net-500*unresolved)/denom if denom else None,'gates':gates,'pass':all(gates.values()),'classification':'insufficient_data_coverage_or_unresolved' if not(gates['coverage_by_year'] and gates['no_unresolved']) else 'fixed_gate_pass' if all(gates.values()) else 'fixed_candidate_reject','orders':0,'actual_fills':0,'note':'Hypothetical quotes, not real receipt, fill, account return or actual funding.'}
