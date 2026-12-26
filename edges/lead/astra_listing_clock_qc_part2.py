"""Second bounded listing-clock audit, reuse exact metadata-only checker."""
from listing_clock_qc import check,stamp,fetch
import json,concurrent.futures as cf
from pathlib import Path
cases=[
('SOLUSDT','cf77f566c9b64cc791fc152679175de8','2020-08-11T06:00:00Z','scheduled'),
('BALUSDT','cf77f566c9b64cc791fc152679175de8','2020-08-11T06:00:00Z','scheduled'),
('BLZUSDT','cf77f566c9b64cc791fc152679175de8','2020-08-11T06:00:00Z','scheduled'),
('DOTUSDT','0c0e20f3e1584d579448a000fe5a0350','2020-08-18T23:00:00Z','scheduled'),
('AVAXUSDT','202d37b746bf46e3ae72b256799007ea','2020-09-22T06:30:00Z','scheduled'),
('FILUSDT','3c3eafef267c42eeaecef98f32297b6c','2020-10-15T17:00:00Z','scheduled'),
('ALGOUSDT','360029772691','2019-06-22T00:00:00Z','scheduled'),
('SHIBUSDT','f1fe616e688b452f9d736753cb2d947a','2021-05-10T11:00:00Z','scheduled'),
('NEARUSDT','1110b21de22e4633bc34710cc4ed2ce3','2020-10-14T05:00:00Z','scheduled'),
('CRVUSDT','673bc384d202445ca6dd234cbd1f13bc','2020-08-15T04:00:00Z','scheduled'),
('FETUSDT','360024623051','2019-02-28T10:00:00Z','scheduled'),
]
codes=sorted({x[1] for x in cases})
with cf.ThreadPoolExecutor(max_workers=4) as p:src=dict(zip(codes,p.map(fetch,codes)))
with cf.ThreadPoolExecutor(max_workers=4) as p:rows=list(p.map(check,cases))
for r in rows:
 pub=src[r['article_code']].get('publication_utc');r.update(publication_utc=pub,first_positive_vs_publication_seconds=(stamp(r['first_positive_start'])-stamp(pub)).total_seconds() if pub and r.get('first_positive_start') else None,review_state='draft',actual_listing_utc=None,known_at=None)
 if r['symbol']=='DOTUSDT':r['note']='Original listing announced already post-redenomination token units; do not multiply price/units at subsequent chain redenomination.'
 if r['symbol']=='SOLUSDT':r['note']='April 9 initial SOL listing only BNB/BTC/BUSD. USDT specifically added Aug11; no prior quote bridge.'
 if r['symbol']=='FETUSDT':r['note']='Original FET USDT history precedes OCEAN/AGIX absorption; do not aggregate their volume.'
out={'state':'source metadata and first positive archived bar, not actual exchange activation, receipt, eligibility or score','sources':src,'rows':rows}
Path('listing_clock_qc_part2.json').write_text(json.dumps(out,indent=2)+'\n')
for r in rows:print(r['symbol'],r['publication_utc'],r.get('first_positive_start'),r.get('first_positive_vs_announced_seconds'),r.get('first_positive_vs_publication_seconds'),r['status'])
