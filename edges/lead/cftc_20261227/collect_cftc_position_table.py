"""Official CFTC futures-only position table. No prices, no performance or signals.
Source archives are latest vintage; report date is NOT publication or receipt date.
"""
import csv,json,datetime as dt,hashlib,pathlib,urllib.parse,urllib.request,collections
BASE='https://publicreporting.cftc.gov/resource/'
CODES={'133741':('btc','TFF','leveraged_money',456),'13874A':('emini_sp500','TFF','leveraged_money',1073),'124603':('dow_5','TFF','leveraged_money',1073),'099741':('euro_fx','TFF','leveraged_money',1073),'096742':('british_pound','TFF','leveraged_money',1073),'088691':('gold','DCOT','managed_money',1073)}
SETS={'TFF':('gpe5-46if','lev_money_positions_long','lev_money_positions_short'),'DCOT':('72hh-3qpy','m_money_positions_long_all','m_money_positions_short_all')}
def collect():
 out={'scope':'CFTC official futures-only report-date table, latest source vintage; paper research context only, no score or trade signal','publication_warning':'report date is as-of, not release. No row-level original publication times verified; no point-in-time strategy test from this table alone. Pre-launch rows backcast; revised history may differ from original.','source_backcast':['https://www.cftc.gov/PressRoom/PressReleases/5943-10','https://www.cftc.gov/PressRoom/PressReleases/5857-10','https://www.cftc.gov/PressRoom/PressReleases/5737-09'],'source_frequency_change':'https://www.cftc.gov/PressRoom/PressReleases/9336-26','sources':{},'markets':{}}
 for kind,(view,lf,sf) in SETS.items():
  codes=[k for k,v in CODES.items() if v[1]==kind]
  fields=['cftc_contract_market_code','market_and_exchange_names','report_date_as_yyyy_mm_dd','open_interest_all',lf,sf]
  where='cftc_contract_market_code in ('+','.join("'"+k+"'" for k in codes)+')'
  q={'$select':','.join(fields),'$where':where,'$order':'cftc_contract_market_code, report_date_as_yyyy_mm_dd','$limit':10000}
  url=BASE+view+'.json?'+urllib.parse.urlencode(q)
  with urllib.request.urlopen(url,timeout=45) as r: raw=r.read(5_000_001); assert r.status==200
  assert len(raw)<=5_000_000
  observed=dt.datetime.now(dt.timezone.utc).isoformat();nodes=json.loads(raw);assert len(nodes)<10000
  out['sources'][kind]={'dataset':view,'query_url':url,'captured_utc':observed,'response_sha256':hashlib.sha256(raw).hexdigest(),'rows':len(nodes),'category':CODES[codes[0]][2],'type':'futures_only'}
  grouped=collections.defaultdict(list);seen=set()
  for x in nodes:
   code=x['cftc_contract_market_code'];assert code in codes
   d=dt.date.fromisoformat(x['report_date_as_yyyy_mm_dd'][:10])
   key=(code,d);assert key not in seen;seen.add(key)
   oi,l,s=(int(x[k]) for k in ('open_interest_all',lf,sf));assert oi>0 and 0<=l<=oi and 0<=s<=oi
   grouped[code].append((d,oi,l,s,x['market_and_exchange_names']))
  for code in codes:
   label,category,group,expected=CODES[code];rows=sorted(grouped[code]);assert len(rows)==expected,(label,len(rows),expected)
   name='cot_'+label+'_futures_only.csv'
   start=dt.date(2010,7,20) if kind=='TFF' else dt.date(2009,9,1)
   with open(name,'w',newline='') as f:
    w=csv.writer(f,lineterminator='\n')
    w.writerow(['report_date','open_interest_contracts','group_long_contracts','group_short_contracts','cftc_code','report_family','group','publication_utc','prelaunch_backcast','market_name'])
    for d,oi,l,s,m in rows:w.writerow([d,oi,l,s,code,kind,group,'',int(d<start),m])
   days=collections.Counter(d.strftime('%A') for d,*_ in rows)
   out['markets'][label]={'code':code,'report_family':kind,'group':group,'rows':len(rows),'first_report_date':str(rows[0][0]),'last_report_date':str(rows[-1][0]),'weekdays':dict(days),'prelaunch_backcast_count':sum(d<start for d,*_ in rows),'market_names':sorted({x[-1] for x in rows}),'sha256':hashlib.sha256(pathlib.Path(name).read_bytes()).hexdigest(),'file':name}
 pathlib.Path('cot_position_manifest.json').write_text(json.dumps(out,indent=2)+'\n')
 print(json.dumps(out,indent=2))
if __name__=='__main__':collect()
