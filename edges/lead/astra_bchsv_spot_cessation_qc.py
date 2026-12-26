"""Audit existing BCHSV all-spot delisting candidate using metadata only.
No returns, no 404=>zero conversion, no inferred membership.
"""
import datetime as dt,urllib.request,hashlib,csv,io,zipfile,json
from pathlib import Path
from decimal import Decimal
from identity_publication_qc import fetch
s='BCHSVUSDT';day='2019-04-22';code='360026666152'
t0=dt.datetime.fromisoformat(day+'T10:00:00+00:00')
url=f'https://data.binance.vision/data/spot/daily/klines/{s}/5m/{s}-5m-{day}.zip'
m=fetch(code)
assert m['state']=='publication_metadata_verified'
p=dt.datetime.fromisoformat(m['publication_utc'].replace('Z','+00:00'))
assert p<t0
blob=urllib.request.urlopen(url,timeout=20).read()
h=hashlib.sha256(blob).hexdigest()
assert h==urllib.request.urlopen(url+'.CHECKSUM',timeout=20).read().decode().split()[0]
times=[];positive=[];n=0;quote=Decimal(0)
with zipfile.ZipFile(io.BytesIO(blob)) as z:
    assert z.namelist()==[f'{s}-5m-{day}.csv']
    for row in csv.reader(io.TextIOWrapper(z.open(z.namelist()[0]))):
        if not row or row[0] in ('open_time','opentime'):continue
        assert len(row)==12
        t=dt.datetime.fromtimestamp(int(row[0])/(1e6 if int(row[0])>=10**15 else 1e3),dt.timezone.utc)
        assert t.date().isoformat()==day and not t.second and t.minute%5==0
        c=int(row[8]);v=Decimal(row[7]);assert c>=0 and v>=0 and (c==0)==(v==0)
        times.append(t);n+=c;quote+=v
        if c:positive.append(t)
assert times==sorted(set(times)) and positive
d=json.load(open('daily/BCHSVUSDT-2019-04.json'))
dr=[r for r in d['rows'] if r[0]==day];assert len(dr)==1
assert n==dr[0][2] and quote==Decimal(dr[0][1])
cat=json.load(open('catalog_manifest.json'))[s];assert cat[-1]['key']==d['key']
after=[t.isoformat() for t in positive if t>=t0]
r={'state':'draft_cessation_candidate_not_membership','symbol':s,'notice_utc':t0.isoformat(),'source':'https://www.binance.com/en/support/announcement/detail/'+code,
   'source_metadata':m,'notice_lead_seconds':(t0-p).total_seconds(),'source_semantic_scope':'notice expressly covers all trading pairs in BCHSV; withdrawal deadline is distinct',
   'daily_5m_archive_url':url,'daily_5m_sha256':h,'daily_1d_monthly_sha256':d['sha256'],'last_catalogue_month':'2019-04',
   'first_positive_start':positive[0].isoformat(),'last_positive_start':positive[-1].isoformat(),'positive_bars':len(positive),'day_bars':len(times),'daily_trades_match':True,'daily_quote_turnover_match':True,
   'contradicting_positive_bars':after,'known_at':None,'mapping_approved':False,'notes':'May/June 2019 first-day HTTP404 remains unknown download state. Current source and cessation-day archive are independent evidence of scheduled closure, not proof of live historical receipt, balance credit or executable fill.'}
Path('bchsv_spot_cessation_qc.json').write_text(json.dumps(r,indent=2)+'\n')
print(json.dumps(r,indent=2))
