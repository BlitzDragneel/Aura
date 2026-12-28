"""HIP3-FX-FIX-01: paper-only unconditional matched-hour print markout."""
import datetime as dt,calendar,math
from statistics import mean
from collections import Counter
from zoneinfo import ZoneInfo
from reopen import prepare,choose,window,tstat,status
PREREG='5fb2ff7f4d73b0f984ceb8e324acba98c4d2a69f'
COINS={'xyz:EUR':1,'xyz:GBP':1,'xyz:JPY':-1}
HOLIDAYS={'2026-11-26'}
def roster():
 result=[]
 for m in range(6,12):
  dates=[dt.date(2026,m,d) for d in range(1,calendar.monthrange(2026,m)[1]+1)]
  dts=sorted([d for d in dates if d.weekday()==1][1:4:2]+[d for d in dates if d.weekday()==3][1:4:2])
  for d in dts:
   for h in (12,16):
    u=dt.datetime.combine(d,dt.time(h),ZoneInfo('Europe/London')).astimezone(dt.timezone.utc)
    result.append({'day':d.isoformat(),'local_hour':h,'utc_day':u.date().isoformat(),'utc_hour':u.hour,'holiday':d.isoformat() in HOLIDAYS})
 assert len(result)==48
 return result
def eval_slot(rows,coin):
 side=COINS[coin]
 en=choose(window(rows,360,660),side)
 if en is None:return status('nonentry','no_matching_entry_print',side=side)
 q=100/en['px'];ex=choose(window(rows,3000,3300),-side,q)
 if ex is None:return status('unresolved','no_matching_exit_print',side=side,entry_offset=en['seconds'])
 ratio=ex['px']/en['px'];gross=side*(ratio-1)*10000
 def net(fee,slip):
  e=1+side*slip/10000;x=ratio*(1-side*slip/10000)
  return 10000*(side*(x-e)-fee/10000*(e+x))
 return status('scored',side=side,entry_offset=en['seconds'],exit_offset=ex['seconds'],gross_bp=gross,standard_bp=net(9,2),growth_bp=net(.9,2),stress_bp=net(9,6))
def aggregate(rows):
 expected=roster();assert len(rows)==48
 by={(r['day'],r['local_hour']):r for r in expected}
 assert set(by)=={(r['day'],r['local_hour']) for r in rows}
 allslots=[]
 for r in rows:
  e=by[(r['day'],r['local_hour'])];assert all(r[k]==e[k] for k in e)
  assert sorted(r['slots'])==sorted(COINS)
  allslots.extend(dict(v,day=r['day'],hour=r['local_hour'],coin=c,holiday=r['holiday']) for c,v in r['slots'].items())
 metrics=('gross_bp','standard_bp','growth_bp','stress_bp')
 def stats(s):
  a=[x for x in s if x['status']=='scored'];ct=Counter(x['status'] for x in s);n=len(s)-ct['holiday']
  return {'slots':len(s),'statuses':dict(ct),'scored_fraction':len(a)/n if n else None,'n_scored':len(a),'wins_standard':sum(x['standard_bp']>0 for x in a),'wins_growth':sum(x['growth_bp']>0 for x in a),**{k:mean(x[k] for x in a) if a else None for k in metrics}}
 hrs={str(h):stats([s for s in allslots if s['hour']==h]) for h in (12,16)}
 half={str(h):{str(k):stats([s for s in allslots if s['hour']==h and (s['day'][5:7]<'09')==(k==1)]) for k in (1,2)} for h in (12,16)}
 assets={c:{str(h):stats([s for s in allslots if s['hour']==h and s['coin']==c]) for h in (12,16)} for c in COINS}
 days=[];pcoin={c:[] for c in COINS}
 for d in sorted({s['day'] for s in allslots}):
  all_d=[s for s in allslots if s['day']==d];complete=all(s['status']=='scored' for s in all_d)
  r={'day':d,'complete':complete,'holiday':all(s['holiday'] for s in all_d),'statuses':dict(Counter(s['status'] for s in all_d))}
  for c in COINS:
   s=[x for x in all_d if x['coin']==c and x['status']=='scored']
   if len(s)==2:
    z={x['hour']:x for x in s}
    pcoin[c].append({k:z[16][k]-z[12][k] for k in metrics})
  for h in (12,16):
   s=[x for x in all_d if x['hour']==h and x['status']=='scored']
   r[str(h)]={'n_scored':len(s),**{k:mean(x[k] for x in s) if len(s)==3 else None for k in metrics}}
  days.append(r)
 active=[r for r in days if r['complete']]
 post={k:[r['16'][k] for r in active] for k in metrics};diff={k:[r['16'][k]-r['12'][k] for r in active] for k in metrics}
 hs={str(i):[r['16']['standard_bp'] for r in active if (r['day'][5:7]<'09')==(i==1)] for i in (1,2)}
 trim=sorted(post['standard_bp'],reverse=True)[2:]
 def positive(a):return bool(a and mean(a)>0)
 def tpass(a):t=tstat(a);return t is not None and t>=2.5
 gates={'coverage':all(v['scored_fraction'] is not None and v['scored_fraction']>=.9 for vs in half.values() for v in vs.values()),'no_unresolved':not any(s['status']=='unresolved' for s in allslots),'min_complete_dates':len(active)>=15 and all(len(v)>=6 for v in hs.values()),'post_gross_and_standard':all(positive(post[k]) and tpass(post[k]) for k in ('gross_bp','standard_bp')),'paired_delta':all(positive(diff[k]) and tpass(diff[k]) for k in ('gross_bp','standard_bp')),'positive_halves':all(positive(v) for v in hs.values()),'stress_positive':positive(post['stress_bp']),'trimmed_positive':positive(trim),'two_assets_positive':sum(v['16']['standard_bp'] is not None and v['16']['standard_bp']>0 for v in assets.values())>=2}
 return {'prereg':PREREG,'total_slots':len(allslots),'hour_stats':hrs,'half_stats':half,'asset_stats':assets,'complete_paired_days':len(active),'paired_by_coin':{c:{'n':len(v),**{k:mean(x[k] for x in v) if v else None for k in metrics}} for c,v in pcoin.items()},'post_paired_mean':{k:mean(a) if a else None for k,a in post.items()},'post_paired_t':{k:tstat(a) for k,a in post.items()},'paired_delta_mean':{k:mean(a) if a else None for k,a in diff.items()},'paired_delta_t':{k:tstat(a) for k,a in diff.items()},'half_standard_means':{k:mean(v) if v else None for k,v in hs.items()},'trimmed_standard_mean':mean(trim) if trim else None,'days':days,'gates':gates,'pass_mechanism_only':all(gates.values()),'classification':'unresolved_or_low_coverage' if not(gates['coverage'] and gates['no_unresolved']) else 'mechanism_only_pass_no_quote_validation' if all(gates.values()) else 'reject_candidate','actual_orders':0,'actual_fills':0}
