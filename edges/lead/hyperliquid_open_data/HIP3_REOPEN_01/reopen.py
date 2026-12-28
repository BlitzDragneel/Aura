"""HIP3-REOPEN-01 paper print diagnostic, no executable quotes."""
import datetime as dt,calendar,math
from collections import Counter
from zoneinfo import ZoneInfo
from statistics import mean,stdev
from decimal import Decimal
PREREG='a1ab317b8920f7c3bd53902dce6240c5f2585fda'
COINS=('xyz:GOLD','xyz:SILVER','xyz:SP500','xyz:XYZ100')
HOLIDAYS={'2026-04-03','2026-05-25','2026-06-19','2026-07-03','2026-09-07','2026-11-26','2026-11-27'}
TZ=ZoneInfo('America/New_York')
def roster():
 out=[]
 for m in range(4,12):
  a=[dt.date(2026,m,d) for d in range(1,calendar.monthrange(2026,m)[1]+1)]
  for d in sorted([z for z in a if z.weekday()==0][::2][:2]+[z for z in a if z.weekday()==1][::2][:2]):
   for h in (18,19):
    u=dt.datetime.combine(d,dt.time(h),TZ).astimezone(dt.timezone.utc)
    out.append({'day':d.isoformat(),'local_hour':h,'utc_day':u.date().isoformat(),'utc_hour':u.hour,'holiday':d.isoformat() in HOLIDAYS})
 assert len(out)==64
 return out
def num(v):
 f=float(v)
 if not math.isfinite(f) or f<=0:raise ValueError('invalid_positive')
 return f
def status(s,reason=None,**kwargs):return {'status':s,**({'reason':reason} if reason else {}),**kwargs}
def window(rows,a,b):return [x for x in rows if a<=x['seconds']<b]
def vwap(rows):
 if len(rows)<10 or {x['side'] for x in rows}!={'A','B'}:return None
 n=sum(x['px']*x['sz'] for x in rows);q=sum(x['sz'] for x in rows)
 return n/q if n>=1000 else None
def choose(rows,side,quantity=None):
 s='B' if side==1 else 'A'
 r=[x for x in rows if x['side']==s and (x['px']*x['sz']>=100 if quantity is None else x['sz']>=quantity)]
 return min(r,key=lambda x:(x['seconds'],-side*x['px'],x['tid'])) if r else None
def prepare(rows,day,hour,coin):
 start=dt.datetime.fromisoformat(f'{day}T{hour:02d}:00:00')
 end=start+dt.timedelta(hours=1);seen=set();out=[];outside=0
 for x in rows:
  if x['coin']!=coin or x['crossed'] is not True:continue
  if x['time'] is None or x['block_time'] is None or x['tid'] is None:raise ValueError('missing_taker_clock_or_tid')
  t=x['time'].replace(tzinfo=None);b=x['block_time'].replace(tzinfo=None)
  if not start<=t<end or not start<=b<end:outside+=1;continue
  if t!=b or x['tid'] in seen or x['side'] not in ('A','B'):raise ValueError('ambiguous_taker')
  seen.add(x['tid'])
  out.append({'seconds':(t-start).total_seconds(),'px':num(x['px']),'sz':num(x['sz']),'tid':x['tid'],'side':x['side']})
 return out,outside
def eval_slot(rows):
 a=window(rows,0,120);b=window(rows,300,420)
 av=vwap(a);bv=vwap(b)
 if av is None or bv is None:return status('missing_signal','thin_initial_windows',n1=len(a),n2=len(b))
 change=10000*math.log(bv/av)
 side=-1 if change>=30 else 1 if change<=-30 else 0
 if not side:return status('neutral',signal_bp=change)
 rec={'signal_bp':change,'side':side}
 en=choose(window(rows,480,540),side)
 if en is None:return status('nonentry','no_matching_entry_print',**rec)
 q=100/en['px'];ex=choose(window(rows,2100,2160),-side,q)
 rec.update(entry_offset=en['seconds'])
 if ex is None:return status('unresolved','no_matching_exit_print',**rec)
 ep,xp=en['px'],ex['px'];ratio=xp/ep;gross=side*(ratio-1)*10000
 def net(slip):
  # fixed quantity, adverse prices, fee 9bp of both slipped notionals
  e=1+side*slip/10000;x=ratio*(1-side*slip/10000)
  return 10000*(side*(x-e)-.0009*(x+e))
 return status('scored',gross_bp=gross,net_bp=net(5),stress_bp=net(11),exit_offset=ex['seconds'],**rec)
def tstat(x):
 if len(x)<2:return None
 s=stdev(x);return mean(x)*math.sqrt(len(x))/s if s>0 else None
def aggregate(rows):
 expected=roster()
 assert len(rows)==64 and sorted((r['day'],r['local_hour']) for r in rows)==sorted((r['day'],r['local_hour']) for r in expected)
 expected_by={(r['day'],r['local_hour']):r for r in expected}
 allslots=[]
 for r in rows:
  e=expected_by[(r['day'],r['local_hour'])]
  assert all(r[k]==e[k] for k in e)
  assert sorted(r['slots'])==sorted(COINS)
  allslots.extend(dict(x,coin=c,day=r['day'],hour=r['local_hour'],holiday=r['holiday']) for c,x in r['slots'].items())
 def stats(s):
  active=[x for x in s if x['status']=='scored'];ct=Counter(x['status'] for x in s);n=len(s)-ct['holiday']
  return {'slots':len(s),'status_counts':dict(ct),'valid_fraction':(ct['neutral']+ct['scored'])/n if n else None,'filled':len(active),'wins_net':sum(x['net_bp']>0 for x in active),**{k:mean(x[k] for x in active) if active else None for k in ('gross_bp','net_bp','stress_bp')}}
 group={}
 for h in (18,19):
  group[str(h)]=stats([s for s in allslots if s['hour']==h])
 half={str(h):{str(k):stats([s for s in allslots if s['hour']==h and (s['day'][5:7]<'08')==(k==1)]) for k in (1,2)} for h in (18,19)}
 assets={c:{str(h):stats([s for s in allslots if s['hour']==h and s['coin']==c]) for h in (18,19)} for c in COINS}
 dates=[]
 for d in sorted({s['day'] for s in allslots}):
  rs=[s for s in allslots if s['day']==d];complete=all(s['status'] in ('neutral','scored') for s in rs)
  row={'day':d,'complete':complete,'holiday':all(s['holiday'] for s in rs),'status_counts':dict(Counter(s['status'] for s in rs))}
  for h in (18,19):
   sc=[s for s in rs if s['hour']==h and s['status']=='scored']
   row[str(h)]={'filled':len(sc),'net_sum_bp':sum(s['net_bp'] for s in sc),'stress_sum_bp':sum(s['stress_bp'] for s in sc)}
  dates.append(row)
 comp=[r for r in dates if r['complete']]
 a=[r['18']['net_sum_bp'] for r in comp];b=[r['18']['net_sum_bp']-r['19']['net_sum_bp'] for r in comp]
 hmeans=[mean([r['18']['net_sum_bp'] for r in comp if (r['day'][5:7]<'08')==(k==1)]) if any((r['day'][5:7]<'08')==(k==1) for r in comp) else None for k in (1,2)]
 trim=sorted(a,reverse=True)[2:];stress=[r['18']['stress_sum_bp'] for r in comp]
 gates={'coverage':all(v['valid_fraction'] is not None and v['valid_fraction']>=.9 for vs in half.values() for v in vs.values()),'no_unresolved':not any(s['status']=='unresolved' for s in allslots),'fills25':group['18']['filled']>=25,'active_dates12':sum(r['18']['filled']>0 for r in comp)>=12,'both_halves_positive':all(x is not None and x>0 for x in hmeans),'net_t':tstat(a) is not None and tstat(a)>=2.5,'delta_t':tstat(b) is not None and tstat(b)>=2.5,'stress_positive':bool(stress and mean(stress)>0),'drop_best_two':bool(trim and mean(trim)>0),'two_assets_positive':sum(v['18']['net_bp'] is not None and v['18']['net_bp']>0 for v in assets.values())>=2}
 return {'prereg':PREREG,'total_slots':len(allslots),'hour_stats':group,'half_stats':half,'asset_stats':assets,'days':dates,'complete_paired_days':len(comp),'active_18_dates':sum(r['18']['filled']>0 for r in comp),'paired_day_mean_net_bp':mean(a) if a else None,'paired_day_net_t':tstat(a),'paired_delta_mean_bp':mean(b) if b else None,'paired_delta_t':tstat(b),'paired_stress_mean_bp':mean(stress) if stress else None,'half_means_bp':hmeans,'trimmed_mean_bp':mean(trim) if trim else None,'gates':gates,'pass_mechanism_only':all(gates.values()),'classification':'unresolved_or_low_coverage' if not(gates['coverage'] and gates['no_unresolved']) else 'mechanism_only_pass_no_quote_validation' if all(gates.values()) else 'reject_candidate','actual_orders':0,'actual_fills':0}
