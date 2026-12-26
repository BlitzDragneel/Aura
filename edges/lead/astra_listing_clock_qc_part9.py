"""Ninth bounded listing-clock audit; source schedule and first archived activity only."""
from listing_clock_qc import check,stamp,fetch
import json,concurrent.futures as cf
from pathlib import Path
cases=[
('GTOUSDT','360030084651','2019-07-01T11:00:00Z','scheduled'),
('XZCUSDT','360041567272','2020-04-07T13:00:00Z','scheduled'),
('WTCUSDT','360041567272','2020-04-07T13:00:00Z','scheduled'),
('DATAUSDT','360041567272','2020-04-07T13:00:00Z','scheduled'),
('NPXSUSDT','360032275071','2019-08-13T11:00:00Z','scheduled'),
('ANYUSDT','331e59fda31149618f697f628d08b6e7','2021-12-04T06:00:00Z','scheduled'),
('STPTUSDT','360041016752','2020-03-25T14:00:00Z','scheduled'),
('FRONTUSDT','789960be49034d57ba1e77a3aff8778f','2021-10-04T10:00:00Z','scheduled'),
('VENUSDT','360005001912','2018-06-22T08:00:00Z','scheduled'),
('EOSUSDT','360004246452','2018-05-28T05:00:00Z','scheduled'),
('BCCUSDT','115002707391',None,'now_available'),
('ZROUSDT','86d3d85e975b4eba802ed65951d69dbd','2024-06-20T13:00:00Z','revised_scheduled'),
]
codes=sorted(set([x[1] for x in cases]+['28a21b10ed23416386b40d263b71cd99']))
with cf.ThreadPoolExecutor(max_workers=4) as p:src=dict(zip(codes,p.map(fetch,codes)))
with cf.ThreadPoolExecutor(max_workers=4) as p:rows=list(p.map(check,cases))
for r in rows:
 pub=src[r['article_code']].get('publication_utc');r.update(publication_utc=pub,first_positive_vs_publication_seconds=(stamp(r['first_positive_start'])-stamp(pub)).total_seconds() if pub and r.get('first_positive_start') else None,review_state='draft',actual_listing_utc=None,known_at=None)
 if r['symbol']=='ZROUSDT':r.update(note='Original 12:00 schedule postponed to 13:00 in separate notice; one-hour original discrepancy preserved.',original_article_code='28a21b10ed23416386b40d263b71cd99',original_planned_open_utc='2024-06-20T12:00:00Z',first_positive_vs_original_seconds=3600.0)
out={'state':'source metadata and first positive archived bar, no returns, credit or membership','sources':src,'rows':rows}
Path('listing_clock_qc_part9.json').write_text(json.dumps(out,indent=2)+'\n')
for r in rows:print(r['symbol'],r['publication_utc'],r.get('first_positive_start'),r.get('first_positive_vs_announced_seconds'),r.get('first_positive_vs_publication_seconds'),r['status'])
