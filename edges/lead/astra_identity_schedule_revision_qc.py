"""Cross-check revised official publication schedules with archive activity only."""
import json,datetime as dt,urllib.request,urllib.error,csv,zipfile,io,hashlib,concurrent.futures as cf
from pathlib import Path
from identity_publication_qc import fetch
source_codes={
 'drep_original':'51eb4f0351194fab957bb23cc6ee52dd',
 'drep_revision':'a2c87d5944cd4856af5aabd2cb8f68b4',
 'drep_completion':'01c27af4303d4d668c8ab2bbc7c79319',
 'eps_plan':'cf9526489aa041508f4cd57612f34119',
 'eps_delay':'4e21b7d402a840928c652e1f74812547',
 'eps_completion':'bab533fdba1e4b2ba21053a7668c2865',
 'bnx_plan':'4d23ada51a2e4fa182835c77d51ba1a9',
 'bnx_revision':'fb6c6a1c6a9947b0bd30d58314ab862c',
 'bnx_completion':'a29c5916cc9f460dbf00ccefa28e19e5',
}
def check(case):
 sym,day,orig,rev=case;url=f'https://data.binance.vision/data/spot/daily/klines/{sym}/5m/{sym}-5m-{day}.zip';out={'symbol':sym,'day':day,'archive_url':url,'reference_utc':orig,'revision_publication_utc':rev}
 try:
  b=urllib.request.urlopen(url,timeout=20).read();dig=hashlib.sha256(b).hexdigest();assert dig==urllib.request.urlopen(url+'.CHECKSUM',timeout=20).read().decode().split()[0]
  ts=[]
  with zipfile.ZipFile(io.BytesIO(b)) as z:
   assert z.namelist()==[f'{sym}-5m-{day}.csv']
   for row in csv.reader(io.TextIOWrapper(z.open(z.namelist()[0]))):
    if not row or row[0] in ('open_time','opentime'):continue
    assert len(row)==12;t=dt.datetime.fromtimestamp(int(row[0])/(1e6 if int(row[0])>=10**15 else 1e3),dt.timezone.utc);assert t.date().isoformat()==day and t.minute%5==0 and not t.second
    if int(row[8])>0:ts.append(t)
  assert ts==sorted(set(ts));o=dt.datetime.fromisoformat(orig.replace('Z','+00:00'));r=dt.datetime.fromisoformat(rev.replace('Z','+00:00')) if rev else None
  out.update(state='verified',sha256=dig,positive_bars=len(ts),first_positive=ts[0].isoformat() if ts else None,last_positive=ts[-1].isoformat() if ts else None,positive_at_or_after_reference=sum(t>=o for t in ts),positive_bar_starts_reference_to_revision_publication=sum(o<=t<r for t in ts) if r else None)
 except Exception as e:out.update(state='unknown',reason=str(e)[:150])
 return out
if __name__=='__main__':
 cache=json.load(open('identity_publication_cache.json'));pub={}
 with cf.ThreadPoolExecutor(max_workers=4) as p:
  pending=[(k,v) for k,v in source_codes.items() if v not in cache]
  for (k,c),r in zip(pending,p.map(fetch,[v for k,v in pending])):cache[c]=r
 for k,c in source_codes.items():pub[k]=cache[c]
 cases=[('DREPUSDT','2021-03-22','2021-03-22T04:00:00Z',pub['drep_revision'].get('publication_utc')),('EPXUSDT','2022-05-18','2022-05-18T04:00:00Z',pub['eps_delay'].get('publication_utc')),('BNXUSDT','2023-02-22','2023-02-22T08:00:00Z',pub['bnx_revision'].get('publication_utc'))]
 with cf.ThreadPoolExecutor(max_workers=3) as p:checks=list(p.map(check,cases))
 result={'state':'pre-rank source semantics; planned vs revised clock and archive activity, no trade return or fill','publications':pub,'cases':checks,'policies':[
 {'identity_row':27,'ratio':'100 old DREP : 1 new DREP','original_halt_utc':'2021-03-22T04:00:00Z','original_open_utc':'2021-03-26T04:00:00Z','revised_halt_utc':'2021-03-29T04:00:00Z','revised_open_utc':'2021-04-02T04:00:00Z','revised_schedule_known_at_candidate':pub['drep_revision'].get('publication_utc'),'ratio_source':'drep_original','schedule_source':'drep_revision','note':'Revision published after originally announced halt; 13 positive 5m bar starts were between old halt and publication, but only first 12 bars had completed by publication. Do not use revised clock earlier than this time.'},
 {'identity_row':28,'ratio':'1 EPS : 88 EPX','original_open_utc':'2022-05-18T04:00:00Z','revised_open_utc':'2022-05-23T04:00:00Z','revised_schedule_known_at_candidate':pub['eps_delay'].get('publication_utc'),'ratio_source':'eps_plan','schedule_source':'eps_delay','note':'Missing early-day archive is unknown by itself; delayed-open notice and later exact positive archive independently support timing.'},
 {'identity_row':38,'ratio':'1 old BNX : 100 new BNX','original_open_utc':'2023-02-24T08:00:00Z','revised_open_utc':'2023-02-22T08:00:00Z','revised_schedule_known_at_candidate':pub['bnx_revision'].get('publication_utc'),'ratio_source':'bnx_plan','schedule_source':'bnx_revision','note':'Revision says swap completed in advance; old UI candles removed at new open, so exact archive is essential. This public completion does not establish individual paper credit. The archive check reference is the revised open (Feb22), not originally planned Feb24.'}
 ]}
 Path('identity_schedule_revision_qc.json').write_text(json.dumps(result,indent=2)+'\n')
 print([(k,v.get('publication_utc'),v.get('state')) for k,v in pub.items()]);print(checks)
