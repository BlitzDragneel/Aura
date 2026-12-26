"""Read trade counts and clock metadata, not price or returns.
Spot archive folder may include limited pre-market trades.
No eligibility, identity reset or venue policy decided here.
"""
import json,datetime as dt,hashlib,io,zipfile,csv,urllib.request,concurrent.futures as cf
from pathlib import Path
from decimal import Decimal
from identity_publication_qc import fetch
def stamp(v):return dt.datetime.fromisoformat(v.replace('Z','+00:00'))
cases={
'SCRUSDT':{
 'announcements':{'pre_open':'22df1ba38f4a4033924a1adecf93735e','pre_end':'765ca1b5b58848fd88c9ee3684b91201','spot_revised':'3fc34fcc2223452bbae21978db6ab002'},
 'pre_open':'2024-10-11T10:00:00Z','pre_end':'2024-10-21T09:00:00Z','spot_original':'2024-10-22T08:00:00Z','spot_open':'2024-10-22T09:00:00Z'},
'USUALUSDT':{
 'announcements':{'pre_open':'7c4bf0dac2de4842984fc7c066204b05','pre_end':'6ee682ab593846d9be3e5cffcf7cfc8b'},
 'pre_open':'2024-11-19T10:00:00Z','pre_end':'2024-12-17T09:00:00Z','spot_open':'2024-12-18T11:00:00Z'}}
def day_audit(arg):
 s,day,p=arg;url=f'https://data.binance.vision/data/spot/daily/klines/{s}/5m/{s}-5m-{day}.zip'
 b=urllib.request.urlopen(url,timeout=20).read();sha=hashlib.sha256(b).hexdigest()
 assert sha==urllib.request.urlopen(url+'.CHECKSUM',timeout=20).read().decode().split()[0]
 times=[];pos=[];total=0;turnover=Decimal(0)
 with zipfile.ZipFile(io.BytesIO(b)) as z:
  assert z.namelist()==[f'{s}-5m-{day}.csv']
  for r in csv.reader(io.TextIOWrapper(z.open(z.namelist()[0]))):
   if not r or r[0] in ('open_time','opentime'):continue
   assert len(r)==12
   t=dt.datetime.fromtimestamp(int(r[0])/(1e6 if int(r[0])>=10**15 else 1e3),dt.timezone.utc)
   assert t.date().isoformat()==day and t.minute%5==0 and not t.second
   n=int(r[8]);q=Decimal(r[7]);assert n>=0 and q>=0 and (n==0)==(q==0)
   times.append(t);total+=n;turnover+=q
   if n:pos.append(t)
 assert times==sorted(set(times)) and pos
 daily=json.load(open(f'daily/{s}-{day[:7]}.json'));r=next(r for r in daily['rows'] if r[0]==day)
 assert total==r[2] and turnover==Decimal(r[1])
 a,e,o=map(stamp,(p['pre_open'],p['pre_end'],p['spot_open']))
 pre=[t for t in pos if a<=t<e];spot=[t for t in pos if t>=o];other=[t for t in pos if t not in pre and t not in spot]
 return {'symbol':s,'day':day,'sha256':sha,'archive_url':url,'exact_daily_sha256':daily['sha256'],'total_bars':len(times),'positive_bars':len(pos),'first_positive_start':pos[0].isoformat(),'last_positive_start':pos[-1].isoformat(),'pre_market_positive_bars':len(pre),'regular_spot_positive_bars':len(spot),'other_positive_bars':len(other),'daily_count_and_turnover_match':True}
def counts(s,p,cut):
 start=dt.date.fromisoformat(cut)-dt.timedelta(days=90);end=dt.date.fromisoformat(cut)
 dat=[]
 for f in Path('daily').glob(s+'-*.json'):
  for d,v,n in json.loads(f.read_text())['rows']:
   if start<=dt.date.fromisoformat(d)<end and n>0:dat.append(d)
 assert len(dat)==len(set(dat))
 pre=[d for d in dat if p['pre_open'][:10]<=d<=p['pre_end'][:10]]
 regular=[d for d in dat if d>=p['spot_open'][:10]]
 assert p['pre_end'][:10]<p['spot_open'][:10]
 return {'month_boundary':cut,'days_with_positive_trades_any_archived_venue':len(dat),'pre_market_positive_days':len(pre),'regular_spot_positive_days':len(regular),'other_positive_days':len(dat)-len(pre)-len(regular),'meets_30_days_any_archived_venue':len(dat)>=30,'meets_30_days_regular_spot_only':len(regular)>=30}
if __name__=='__main__':
 codes=sorted(set([v for c in cases.values() for v in c['announcements'].values()]+['e6db38d921e4416384546dcf94cbf06a','5e1eb05676a0492f889db144b46d439b','8665b792cf804a57bb01b6ea11772746']))
 with cf.ThreadPoolExecutor(max_workers=4) as ex:src=dict(zip(codes,ex.map(fetch,codes)))
 assert all(v['state']=='publication_metadata_verified' for v in src.values())
 args=[(s,d,p) for s,p in cases.items() for d in sorted({p[k][:10] for k in ('pre_open','pre_end','spot_open')})]
 with cf.ThreadPoolExecutor(max_workers=4) as ex:rows=list(ex.map(day_audit,args))
 results={s:counts(s,p,'2025-01-01') for s,p in cases.items()}
 q=json.load(open('monthly_boundary_work_audit_2025-01.json'));u=next(r for r in q['audit'] if r['symbol']=='USUALUSDT' and r['month']=='2025-01')
 results['USUALUSDT'].update(raw_nominal_queue_rank=u['raw_rank'],nominal_queue_manifest_sha256=q['manifest_sha256'],nominal_queue_rank_note='Raw nominal queue position only, expressly not a frozen eligible list. Minimum 30 activity days test differs if venue is restricted to regular spot.')
 out={'state':'venue regime distinction pending peer ruling; no membership/score','cases':cases,'source_metadata':src,'boundary_days':rows,'prior_90_day_activity_diagnostic':results,
      'source_scope':'Binance spot pre-market restricts eligible accounts/holding amounts and suspends transfer/deposit/withdrawal; actual token trading but not ordinary spot. Raw archive folder does not separate regime.',
      'future_case_RED':{'pre_open':'2025-02-28T10:00:00Z','pre_end':'2025-03-06T09:00:00Z','regular_spot_open':'2025-03-06T13:00:00Z','same_day_transition_requires_intraday_count_split':True,'price_cap_first_72h':True,'archive_not_checked':True},
      'notes':'Current source metadata not historical receipt or execution evidence. No final ranking or decision on eligibility; do not bridge interruption or assume pre-market volumes are ordinary spot.'}
 Path('premarket_spot_venue_qc.json').write_text(json.dumps(out,indent=2)+'\n')
 for r in rows:print(r['symbol'],r['day'],r['first_positive_start'],r['last_positive_start'],r['pre_market_positive_bars'],r['regular_spot_positive_bars'],r['other_positive_bars'])
 print(results)
