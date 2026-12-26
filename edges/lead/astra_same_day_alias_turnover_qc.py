"""Metadata-only same-day alias turnover audit; no OHLC price fields stored/read.
Validates exact 5m trade count and quote-turnover sums vs monthly daily rows,
and approved source-clock candidates without promoting any identity.
"""
import csv,datetime as dt,decimal,hashlib,io,json,re,urllib.request,urllib.parse,zipfile
from pathlib import Path
D=decimal.Decimal
UTC=dt.timezone.utc
def sha(b):return hashlib.sha256(b).hexdigest()
def us(s):return int(dt.datetime.fromisoformat(s.replace('Z','+00:00')).timestamp())*1000000
def stamp(i):
 i=int(i)
 if 10**12<=i<10**14:return i*1000,1000
 if 10**15<=i<10**17:return i,1
 raise ValueError('bad timestamp')
def read5(blob,s,day,lo,hi):
 expected=f'{s}-5m-{day}.csv';start=us(day+'T00:00:00Z');end=start+86400000000;seen=set();positive=[];qtotal=D(0);n_total=0
 with zipfile.ZipFile(io.BytesIO(blob)) as z:
  if z.namelist()!=[expected]:raise ValueError('bad zip path')
  for r in csv.reader(io.TextIOWrapper(z.open(expected))):
   if not r or r[0] in ('open_time','opentime'):continue
   if len(r)!=12:raise ValueError('schema')
   t,u=stamp(r[0]);close,cu=stamp(r[6])
   if not start<=t<end or (t-start)%300000000 or close!=t+300000000-u or u!=cu or t in seen:raise ValueError('clock/grid')
   seen.add(t);n=int(r[8]);q=D(r[7])
   if not q.is_finite() or q<0 or n<0 or (q>0)!=(n>0):raise ValueError('trade-count/turnover mismatch')
   qtotal+=q;n_total+=n
   if n:positive.append(t)
 return {'candles':len(seen),'positive_bars':len(positive),'quote_turnover':str(qtotal),'trade_count':n_total,
         'first_positive_utc':dt.datetime.fromtimestamp(min(positive)/1000000,UTC).isoformat() if positive else None,
         'last_positive_end_utc':dt.datetime.fromtimestamp((max(positive)+300000000)/1000000,UTC).isoformat() if positive else None,
         'positive_bars_outside_notice_interval':sum(t<lo or t+300000000>hi for t in positive)}
def fetch(s,day):
 url='https://data.binance.vision/data/spot/daily/klines/'+urllib.parse.quote(f'{s}/5m/{s}-5m-{day}.zip',safe='/')
 with urllib.request.urlopen(url,timeout=20) as f:b=f.read(8_000_001)
 with urllib.request.urlopen(url+'.CHECKSUM',timeout=20) as f:h=f.read(1024).decode().split()[0]
 if len(b)>8_000_000 or not re.fullmatch('[0-9a-fA-F]{64}',h) or sha(b)!=h.lower():raise ValueError('checksum or size')
 return b,url
def run():
 graphp=Path('candidate_identity_edges_terra_overlay.json');graph=json.loads(graphp.read_text());segments={x['segment_id']:x for x in graph['segments']};same=[]
 for e in graph['edges']:
  a,b=segments[e['from_segment']],segments[e['to_segment']]
  f,t=a['until_utc'],b['from_utc']
  if e['kind_candidate'] in ('fixed_conversion','pair_relist_no_unit_change') and f and t and f[:10]==t[:10]:same.append((e,a,b))
 assert len(same)==1
 e,a,b=same[0];day=a['until_utc'][:10];rows=[]
 for seg,lo,hi in [(a,day+'T00:00:00Z',a['until_utc']),(b,b['from_utc'],(dt.date.fromisoformat(day)+dt.timedelta(days=1)).isoformat()+'T00:00:00Z')]:
  s=seg['symbol'];p=Path('daily')/f'{s}-{day[:7]}.json';d=json.loads(p.read_text());r=next(x for x in d['rows'] if x[0]==day)
  assert d['key']==f'data/spot/monthly/klines/{s}/1d/{s}-1d-{day[:7]}.zip' and re.fullmatch('[0-9a-f]{64}',d['sha256'])
  blob,url=fetch(s,day);v=read5(blob,s,day,us(lo),us(hi));q=D(v['quote_turnover']);n=v['trade_count']
  rec={'symbol':s,'segment_id':seg['segment_id'],'day':day,'archive_5m_url':url,'archive_5m_sha256':sha(blob),'daily_archive_sha256':d['sha256'],
       'notice_interval_start':lo,'notice_interval_end_exclusive':hi,**v,'daily_quote_turnover':r[1],'daily_trade_count':r[2],
       'turnover_difference_5m_less_daily':str(q-D(r[1])),'count_difference_5m_less_daily':n-r[2]}
  rows.append(rec)
 checked=all(r['positive_bars_outside_notice_interval']==0 and D(r['turnover_difference_5m_less_daily'])==0 and r['count_difference_5m_less_daily']==0 for r in rows)
 no_overlap=us(rows[0]['last_positive_end_utc'])<=us(rows[1]['first_positive_utc'])
 out={'status':'draft_same_day_nonoverlap_candidate' if checked and no_overlap else 'blocked_metadata_mismatch','graph_sha256':sha(graphp.read_bytes()),'edge':e,'source':'https://www.binance.com/en/support/announcement/360037219511','source_publication_utc':'2019-11-27T06:08:12Z','same_day_fixed_alias_pairs':len(same),'rows':rows,'positive_intervals_disjoint':no_overlap,'same_day_unique_positive_days_if_mapping_approved':1 if checked and no_overlap else None,'combined_quote_turnover_if_mapping_approved':str(sum(D(r['quote_turnover']) for r in rows)) if checked and no_overlap else None,'receipt_utc':dt.datetime.now(UTC).isoformat(),'note':'Metadata only; no final identity, source vintage, actual holder credit or membership/score. Daily count/turnover parity required exactly, not tolerance.'}
 Path('same_day_alias_turnover_qc.json').write_text(json.dumps(out,indent=2)+'\n');print(json.dumps(out,indent=2))
def fixtures():
 s='XUSDT';day='2024-02-01';start=us(day+'T00:00:00Z')
 def row(t,n,q):return [str(t//1000),'0','0','0','0','0',str((t+300000000-1000)//1000),q,str(n),'0','0','0']
 def blob(rows):
  b=io.BytesIO()
  with zipfile.ZipFile(b,'w') as z:z.writestr(f'{s}-5m-{day}.csv','\n'.join(','.join(r) for r in rows))
  return b.getvalue()
 a=read5(blob([row(start,2,'3.5'),row(start+300000000,1,'1.25')]),s,day,start,start+600000000)
 assert a['quote_turnover']=='4.75' and a['trade_count']==3 and a['positive_bars_outside_notice_interval']==0
 assert read5(blob([row(start,1,'2')]),s,day,start+300000000,start+600000000)['positive_bars_outside_notice_interval']==1
 for rows in [[row(start,1,'0')],[row(start,0,'1')],[row(start,1,'1'),row(start,1,'1')]]:
  try:read5(blob(rows),s,day,start,start+600000000)
  except ValueError:pass
  else:raise AssertionError(rows)
 print('PASS 5 synthetic metadata checks')
if __name__=='__main__':
 import sys
 if '--self-test' in sys.argv:fixtures()
 else:run()
