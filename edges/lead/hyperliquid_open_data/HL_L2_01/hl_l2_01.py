"""Fixed HL-L2-01 paper quote replay, prereg cbe32462... . No orders or live fills."""
from datetime import datetime,timezone
from decimal import Decimal
from dataclasses import dataclass
from bisect import bisect_left,bisect_right
from statistics import mean,stdev,median
from collections import Counter,defaultdict
import json,re,math
NS=1_000_000_000; MS=1_000_000
COINS=('BTC','ETH');MINUTES=tuple(range(5,51,5));PREREG='cbe32462bbf9ba44f26808e1f901a68b8130751c'
def roster():
    return [(f'{y}{m:02d}{d:02d}',((m-1)*8+(16 if d==22 else 0))%24,c) for y in (2024,2025,2026) for m in range(1,12 if y==2026 else 13) for d in (8,22) for c in COINS]
def base_ns(day,hour):
    return int(datetime.strptime(day,'%Y%m%d').replace(hour=hour,tzinfo=timezone.utc).timestamp())*NS
def wall_ns(s):
    m=re.fullmatch(r'(\d{4}-\d\d-\d\dT\d\d:\d\d:\d\d)\.(\d{1,9})',s)
    if not m:raise ValueError('unexpected_unzoned_outer_clock')
    return int(datetime.fromisoformat(m[1]).replace(tzinfo=timezone.utc).timestamp())*NS+int(m[2].ljust(9,'0'))
def positive(v):
    x=float(v)
    if not math.isfinite(x) or x<=0:raise ValueError('invalid_positive_level')
    return x
@dataclass(frozen=True,slots=True)
class Book:
    event:int
    outer:int
    bid:float
    ask:float
    bid_size:float
    ask_size:float
    imbalance:Decimal
    @property
    def depth_ok(self):return min(self.bid*self.bid_size,self.ask*self.ask_size)>=100
    @property
    def clock_ok(self):return 0<=self.outer-self.event<=10*NS
def parse_book_rows(raw,day,hour,coin):
    start=base_ns(day,hour);end=start+3600*NS
    books=[];qc=Counter();last_e=last_o=None;last_levels=None
    for line in raw.splitlines():
        qc['raw_rows']+=1
        row=json.loads(line);outer=wall_ns(row['time']);d=row['raw']['data']
        if row.get('ver_num')!=1 or row['raw']['channel']!='l2Book' or d['coin']!=coin or type(d['time']) is not int:raise ValueError('bad_market_schema')
        ev=d['time']*MS
        if last_e is not None and (ev<last_e or outer<last_o):raise ValueError('clock_regression')
        if not start<=outer<end:raise ValueError('outer_outside_partition_hour')
        levels=d['levels']
        if len(levels)!=2 or not all(levels):raise ValueError('empty_or_wrong_book_sides')
        for i,side in enumerate(levels):
            prev=None
            for lv in side:
                x=positive(lv['px']);z=positive(lv['sz'])
                if type(lv['n']) is not int or lv['n']<=0:raise ValueError('bad_order_count')
                if prev is not None and ((i==0 and x>=prev) or (i==1 and x<=prev)):raise ValueError('unsorted_book')
                prev=x
        bp,ap=positive(levels[0][0]['px']),positive(levels[1][0]['px'])
        if bp>=ap:raise ValueError('crossed_or_locked_book')
        if ev==last_e:
            if levels!=last_levels:raise ValueError('conflicting_duplicate_clock')
            qc['duplicate_identical']+=1;last_o=outer;continue
        if last_e is not None:
            qc['max_event_gap_ms']=max(qc['max_event_gap_ms'],(ev-last_e)//MS)
        last_e,last_o,last_levels=ev,outer,levels
        if not start<=ev<end:qc['event_outside_hour']+=1;continue
        bs,az=Decimal(levels[0][0]['sz']),Decimal(levels[1][0]['sz'])
        I=(bs-az)/(bs+az)
        b=Book(ev,outer,bp,ap,float(bs),float(az),I)
        if not b.clock_ok:qc['execution_clock_outside_0_10s']+=1
        books.append(b);qc['in_hour_unique']+=1
    if not books:raise ValueError('no_in_hour_books')
    return books,dict(qc)
def outcome(entry,exit,side):
    ep=entry.ask if side==1 else entry.bid
    xp=exit.bid if side==1 else exit.ask
    ratio=xp/ep
    gross=10000*side*(ratio-1)
    return {'gross_bp':gross,'net_bp':gross-6.5*(1+ratio),'stress_net_bp':gross-10*(1+ratio)}
def eval_slot(books,events,T):
    rec={'minute':int((T//NS%3600)//60),'decision_event_ms':T//MS}
    j=bisect_right(events,T-10*NS)
    if j<2 or books[j-2].event<T-12*NS or books[j-1].outer>T or books[j-2].outer>T:
        return {**rec,'status':'missing_signal_book','reason':'two_distinct_past_books_not_available'}
    a,b=books[j-2:j]
    rec.update(signal_event_offsets_ms=[(x.event-T)//MS for x in (a,b)],signal_wall_projection_offsets_ms=[(x.outer-T)/MS for x in (a,b)],signal_imbalance=[float(x.imbalance) for x in (a,b)])
    side=1 if min(a.imbalance,b.imbalance)>=Decimal('.5') else -1 if max(a.imbalance,b.imbalance)<=Decimal('-.5') else 0
    if not side:return {**rec,'status':'neutral'}
    rec['side']=side
    k=bisect_left(events,T+2*NS)
    if k==len(events) or events[k]>T+4*NS:return {**rec,'status':'nonentry','reason':'no_quote_in_entry_window'}
    en=books[k]
    rec.update(entry_event_offset_ms=(en.event-T)//MS,entry_outer_minus_event_ms=(en.outer-en.event)/MS)
    if not en.clock_ok or not en.depth_ok:return {**rec,'status':'nonentry','reason':'first_quote_clock_or_depth'}
    due=en.event+240*NS
    k=bisect_left(events,due)
    if k==len(events) or events[k]>due+2*NS:return {**rec,'status':'unresolved','reason':'no_quote_in_exit_window'}
    ex=books[k]
    rec.update(exit_event_offset_ms=(ex.event-T)//MS,exit_outer_minus_event_ms=(ex.outer-ex.event)/MS)
    if not ex.clock_ok or not ex.depth_ok:return {**rec,'status':'unresolved','reason':'first_exit_quote_clock_or_depth'}
    act=outcome(en,ex,side);other=outcome(en,ex,-side)
    mid=10000*side*((ex.bid+ex.ask)/(en.bid+en.ask)-1)
    return {**rec,'status':'scored',**act,'random_expected_net_bp':(act['net_bp']+other['net_bp'])/2,'mid_markout_bp':mid}
def eval_hour(raw,day,hour,coin):
    books,qc=parse_book_rows(raw,day,hour,coin)
    start=base_ns(day,hour);events=[b.event for b in books]
    return {'day':day,'hour':hour,'coin':coin,'status':'valid_file','qc':qc,'slots':[eval_slot(books,events,start+m*60*NS) for m in MINUTES]}
def failed_file(day,hour,coin,reason,status='missing_file'):
    return {'day':day,'hour':hour,'coin':coin,'status':status,'reason':reason,'slots':[{'minute':m,'status':'missing_file'} for m in MINUTES]}
def tstat(x):
    if len(x)<2:return None
    sd=stdev(x)
    return mean(x)*math.sqrt(len(x))/sd if sd else None
def stats(s):
    return {'n':len(s),'wins_net':sum(x['net_bp']>0 for x in s),'mean_gross_bp':mean(x['gross_bp'] for x in s) if s else None,'mean_net_bp':mean(x['net_bp'] for x in s) if s else None,'mean_stress_net_bp':mean(x['stress_net_bp'] for x in s) if s else None,'mean_random_net_bp':mean(x['random_expected_net_bp'] for x in s) if s else None,'mean_mid_markout_bp':mean(x['mid_markout_bp'] for x in s) if s else None}
def summary(files,require_complete=True):
    expected=set(roster());actual={(x['day'],x['hour'],x['coin']) for x in files}
    if len(actual)!=len(files) or not actual<=expected or (require_complete and actual!=expected):raise ValueError('incomplete_or_duplicate_roster')
    for r in files:
        if sorted(s['minute'] for s in r['slots'])!=list(MINUTES):raise ValueError('bad_slot_roster')
    scored=[];days=defaultdict(list);byyear=defaultdict(list);byasset=defaultdict(list);bymonth=defaultdict(list);byhour=defaultdict(list)
    for f in files:
        days[f['day']].append(f);byyear[f['day'][:4]].append(f);byasset[f['coin']].append(f);bymonth[f['day'][:6]].append(f);byhour[str(f['hour'])].append(f)
        scored.extend({**s,'day':f['day'],'coin':f['coin']} for s in f['slots'] if s['status']=='scored')
    def breakdown(rows):
        slots=[s for f in rows for s in f['slots']]
        count=Counter(s['status'] for s in slots)
        valid=sum(count[k] for k in ('neutral','nonentry','unresolved','scored'))
        return {'expected_files':len(rows),'valid_files':sum(f['status']=='valid_file' for f in rows),'expected_decisions':len(slots),'valid_decisions':valid,'statuses':dict(count),**stats([s for s in slots if s['status']=='scored']),'filled_dates':len({f['day'] for f in rows if any(s['status']=='scored' for s in f['slots'])})}
    dayrows=[]
    for day,fs in sorted(days.items()):
        slots=[s for f in fs for s in f['slots']]
        filled=[s for s in slots if s['status']=='scored']
        complete=len(fs)==2 and all(f['status']=='valid_file' for f in fs) and not any(s['status'] in ('missing_signal_book','missing_file','unresolved') for s in slots)
        dayrows.append({'day':day,'complete':complete,'filled':len(filled),'statuses':dict(Counter(s['status'] for s in slots)),'sum_net_bp':sum(s['net_bp'] for s in filled),'sum_delta_random_bp':sum(s['net_bp']-s['random_expected_net_bp'] for s in filled)})
    d=[r for r in dayrows if r['complete']]
    dp=[r['sum_net_bp'] for r in d];dr=[r['sum_delta_random_bp'] for r in d]
    positive_days=sorted((r for r in d if r['sum_net_bp']>0),key=lambda r:r['sum_net_bp'],reverse=True)[:2]
    remove={r['day'] for r in positive_days};rest=[r['sum_net_bp'] for r in d if r['day'] not in remove]
    years={k:breakdown(v) for k,v in sorted(byyear.items())};assets={k:breakdown(v) for k,v in sorted(byasset.items())}
    a=breakdown(files)
    gates={'complete_expected_roster':actual==expected,'year_file_coverage':len(years)==3 and all(x['valid_files']/x['expected_files']>=.9 for x in years.values()),'year_decision_coverage':len(years)==3 and all(x['valid_decisions']/x['expected_decisions']>=.9 for x in years.values()),'n_fills':len(scored)>=100,'n_filled_dates':a['filled_dates']>=25,'year_filled_dates':len(years)==3 and all(x['filled_dates']>=10 for x in years.values()),'no_unresolved':a['statuses'].get('unresolved',0)==0,'positive_net_mean':bool(scored and a['mean_net_bp']>0),'day_t':tstat(dp) is not None and tstat(dp)>=2.5,'all_year_net_positive':len(years)==3 and all(x['mean_net_bp'] is not None and x['mean_net_bp']>0 for x in years.values()),'both_asset_net_positive':len(assets)==2 and all(x['mean_net_bp'] is not None and x['mean_net_bp']>0 for x in assets.values()),'drop_top2_positive':len(remove)==2 and bool(rest and mean(rest)>0),'stress_positive':bool(scored and a['mean_stress_net_bp']>0),'random_comparator_t':bool(dr and mean(dr)>0 and tstat(dr) is not None and tstat(dr)>=2.5)}
    unr=a['statuses'].get('unresolved',0)
    return {'prereg':PREREG,'expected_roster_files':140,'expected_calendar_days':70,'expected_decisions':1400,'observed_files':len(files),'overall':a,'years':years,'assets':assets,'months':{k:breakdown(v) for k,v in sorted(bymonth.items())},'hours':{k:breakdown(v) for k,v in sorted(byhour.items())},'complete_days':len(d),'incomplete_days':len(dayrows)-len(d),'primary_day_mean_sum_bp':mean(dp) if dp else None,'primary_day_t':tstat(dp),'random_delta_day_mean_bp':mean(dr) if dr else None,'random_delta_day_t':tstat(dr),'drop_top2_days':sorted(remove),'drop_top2_day_mean_sum_bp':mean(rest) if rest else None,'all_scored_mean_with_unresolved_stress_minus500bp':(sum(x['net_bp'] for x in scored)-500*unr)/(len(scored)+unr) if len(scored)+unr else None,'days':dayrows,'gate_results':gates,'pass':all(gates.values()),'classification':('insufficient_data_coverage_or_unresolved' if not (gates['complete_expected_roster'] and gates['year_file_coverage'] and gates['year_decision_coverage'] and gates['no_unresolved']) else 'fixed_gate_pass' if all(gates.values()) else 'fixed_candidate_reject'),'actual_orders':0,'actual_fills':0,'note':'Hypothetical delayed snapshot markouts, not actual historical receipt, fill or account equity; no position overlaps per coin or crosses UTC funding hour. Day sums equal fixed notional opportunity marks, not compounding.'}
