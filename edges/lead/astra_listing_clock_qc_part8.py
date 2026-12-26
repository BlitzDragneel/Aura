"""Eighth bounded listing-clock audit; source schedule and first archived activity only."""
from listing_clock_qc import check,stamp,fetch
import json,concurrent.futures as cf
from pathlib import Path
cases=[
('MCOUSDT','360036032032','2019-11-19T10:00:00Z','scheduled'),
('STRATUSDT','360039968311','2020-02-19T09:00:00Z','scheduled'),
('AIONUSDT','360039968311','2020-02-19T09:00:00Z','scheduled'),
('RGTUSDT','f9e1123ffc12458795716a0e027ff07a','2021-11-05T06:00:00Z','scheduled'),
('TRIBEUSDT','d22b03e28ba64f3cbde5e8a0aea55c66','2021-08-24T06:00:00Z','scheduled'),
('TVKUSDT','2b940ba95e7d40b2b17f70ca2545b427','2021-08-06T10:00:00Z','scheduled'),
('OMUSDT','8ccb514ecc664a7d93c71ea9eb173905','2021-03-08T09:00:00Z','scheduled'),
('UTKUSDT','d3df88f8d4d74b3e9bf0097c593a2f30','2020-10-02T06:00:00Z','scheduled'),
('ORNUSDT','baeed0c6ce084114a66ac0a07a667eef','2020-09-30T06:00:00Z','scheduled'),
('DENTUSDT','360032561852','2019-08-27T04:00:00Z','scheduled'),
('MFTUSDT','360032561852','2019-08-27T04:00:00Z','scheduled'),
('KEYUSDT','360032561852','2019-08-27T04:00:00Z','scheduled'),
('STORMUSDT','360032561852','2019-08-27T04:00:00Z','scheduled'),
('DOCKUSDT','360032561852','2019-08-27T04:00:00Z','scheduled'),
('WANUSDT','360032561852','2019-08-27T04:00:00Z','scheduled'),
('FUNUSDT','360032561852','2019-08-27T04:00:00Z','scheduled'),
('CVCUSDT','360032561852','2019-08-27T04:00:00Z','scheduled'),
('GXSUSDT','360043525151','2020-05-13T14:00:00Z','scheduled'),
('QUICKUSDT','06ab746ef04844b8a668ee4791ec76e0','2021-08-13T12:00:00Z','scheduled'),
]
codes=sorted(set([x[1] for x in cases]))
with cf.ThreadPoolExecutor(max_workers=4) as p:src=dict(zip(codes,p.map(fetch,codes)))
with cf.ThreadPoolExecutor(max_workers=4) as p:rows=list(p.map(check,cases))
for r in rows:
 pub=src[r['article_code']].get('publication_utc');r.update(publication_utc=pub,first_positive_vs_publication_seconds=(stamp(r['first_positive_start'])-stamp(pub)).total_seconds() if pub and r.get('first_positive_start') else None,review_state='draft',actual_listing_utc=None,known_at=None)
out={'state':'source metadata and first positive archived bar, no returns, credit or membership','sources':src,'rows':rows}
Path('listing_clock_qc_part8.json').write_text(json.dumps(out,indent=2)+'\n')
for r in rows:print(r['symbol'],r['publication_utc'],r.get('first_positive_start'),r.get('first_positive_vs_announced_seconds'),r.get('first_positive_vs_publication_seconds'),r['status'])
