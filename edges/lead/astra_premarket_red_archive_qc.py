"""RED premarket and regular spot transition metadata, no returns or eligibility."""
from premarket_venue_split_guard import split,utc
from pathlib import Path
import csv,zipfile,io,datetime as dt,json,hashlib,urllib.request,concurrent.futures as cf
from decimal import Decimal
s='REDUSDT';source=json.load(open('premarket_red_revision_qc.json'));t=source['times']
def audit(day):
    url=f'https://data.binance.vision/data/spot/daily/klines/{s}/5m/{s}-5m-{day}.zip'
    b=urllib.request.urlopen(url,timeout=20).read();h=hashlib.sha256(b).hexdigest()
    assert h==urllib.request.urlopen(url+'.CHECKSUM',timeout=20).read().decode().split()[0]
    rows=[]
    with zipfile.ZipFile(io.BytesIO(b)) as z:
        assert z.namelist()==[f'{s}-5m-{day}.csv']
        for r in csv.reader(io.TextIOWrapper(z.open(z.namelist()[0]))):
            if not r or r[0] in ('open_time','opentime'):continue
            assert len(r)==12
            clock=dt.datetime.fromtimestamp(int(r[0])/(10**6 if int(r[0])>=10**15 else 1000),dt.timezone.utc)
            rows.append({'open':clock.isoformat(),'trades':int(r[8]),'turnover':r[7]})
    m=json.load(open(f'daily/{s}-{day[:7]}.json'));d=next(x for x in m['rows'] if x[0]==day)
    q=split(day,rows,t['pre_open'],t['pre_end'],t['regular_open_revised'],d[2],d[1])
    y={}
    for k,v in q['phases'].items():
        y[k]={**v,'turnover':str(v['turnover'])}
    pos=[utc(r['open']) for r in rows if r['trades']>0]
    a,e,o=map(utc,(t['pre_open'],t['pre_end'],t['regular_open_revised']))
    pre=[z for z in pos if a<=z<e];spot=[z for z in pos if z>=o]
    fmt=lambda x:x.isoformat() if x else None
    return {'day':day,'archive_url':url,'sha256':h,'exact_daily_1d_monthly_sha256':m['sha256'],'total_grid_rows':len(rows),
     'pre_first_positive':fmt(min(pre)) if pre else None,'pre_last_positive':fmt(max(pre)) if pre else None,
     'regular_first_positive':fmt(min(spot)) if spot else None,'regular_last_positive':fmt(max(spot)) if spot else None,
     'daily_trade_count_and_turnover_exact':True,'phases':y,'any_venue_positive_day':q['any_venue_positive_day'],'regular_spot_positive_day':q['regular_spot_positive_day'],
     'missing_grid_slots':q['missing_grid_slots'],'rank_allowed':False}
if __name__=='__main__':
    with cf.ThreadPoolExecutor(max_workers=2) as ex:rows=list(ex.map(audit,['2025-02-28','2025-03-06']))
    assert rows[0]['pre_first_positive']==utc(t['pre_open']).isoformat()
    assert rows[1]['pre_last_positive']==(utc(t['pre_end'])-dt.timedelta(minutes=5)).isoformat()
    assert rows[1]['regular_first_positive']==utc(t['regular_open_revised']).isoformat()
    out={'state':'draft verified venue-clock/aggregate parity only','symbol':s,'source_revision_artifact_sha256':hashlib.sha256(Path('premarket_red_revision_qc.json').read_bytes()).hexdigest(),'rows':rows,
      'notes':'Regular spot first observed 16:00 after suspension and 7-hour interruption after restricted pre-market. March 6 is a single day; daily total combines premarket and ordinary venue. Use only reviewed venue policy before selecting ordinary spot turnover; do not bridge interruption or treat missing rows as explicit zero. No actual fill or historical source receipt.'}
    Path('premarket_red_archive_qc.json').write_text(json.dumps(out,indent=2)+'\n')
    for r in rows:print(r['day'],r['pre_first_positive'],r['pre_last_positive'],r['regular_first_positive'],r['regular_last_positive'],r['phases'],r['missing_grid_slots'])
