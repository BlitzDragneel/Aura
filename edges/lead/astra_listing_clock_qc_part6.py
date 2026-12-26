"""Sixth bounded listing-clock audit; source schedule and first archived activity only."""
from listing_clock_qc import check,stamp,fetch
import json,concurrent.futures as cf
from pathlib import Path
cases=[
('DREPUSDT','360038501652','2020-01-16T14:00:00Z','scheduled'),
('SUNUSDT','2e71a1586f0b445280024d8b4358ef62','2020-09-21T14:00:00Z','scheduled'),
('BZRXUSDT','db1f08bcb1624b29b3d19ebc2e62e1eb','2020-08-31T07:00:00Z','scheduled'),
('OCEANUSDT','9b6968ab7db84b5e98e55e8bcd2db094','2020-08-19T08:00:00Z','scheduled'),
('BNXUSDT','0337a0095c5b47f09a4882b6af624bdd','2021-11-04T11:00:00Z','revised_current_source'),
('GALUSDT','ea7c702d59a84dc29e2ed7ab3ad24c38','2022-05-05T12:00:00Z','scheduled'),
('LOKAUSDT','db548cd60c724930a293f120075b66d2','2022-01-20T12:00:00Z','scheduled'),
('FXSUSDT','cb41b236c2174112be0a41be5d97fd5d','2021-12-10T09:00:00Z','scheduled'),
('NUUSDT','42b8a2c991a54523a8249d4691b6154c','2021-06-04T05:30:00Z','scheduled'),
('KEEPUSDT','ed88b0ac99554ad7a5c7cae58fb0f492','2021-06-17T06:00:00Z','scheduled'),
('EPSUSDT','1bd8869e95ec4bf9b01b6b31361d7f84','2021-04-02T09:00:00Z','scheduled'),
('KLAYUSDT','524db9d9791a4a989f6c242508e26dd3','2021-06-24T08:00:00Z','scheduled'),
]
codes=sorted(set([x[1] for x in cases]))
with cf.ThreadPoolExecutor(max_workers=4) as p:src=dict(zip(codes,p.map(fetch,codes)))
with cf.ThreadPoolExecutor(max_workers=4) as p:rows=list(p.map(check,cases))
for r in rows:
 pub=src[r['article_code']].get('publication_utc');r.update(publication_utc=pub,first_positive_vs_publication_seconds=(stamp(r['first_positive_start'])-stamp(pub)).total_seconds() if pub and r.get('first_positive_start') else None,review_state='draft',actual_listing_utc=None,known_at=None)
 if r['symbol']=='BNXUSDT':r['note']='Current notice explicitly says listing and withdrawal dates updated Nov 4 2021; exact amendment clock not verified. Original first activity not proof of historical notice receipt.'
 if r['symbol']=='EPSUSDT':r['note']='Notice amended Apr 2 description of project, not stated listing clock.'
out={'state':'source metadata and first positive archived bar, no returns, credit or membership','sources':src,'rows':rows}
Path('listing_clock_qc_part6.json').write_text(json.dumps(out,indent=2)+'\n')
for r in rows:print(r['symbol'],r['publication_utc'],r.get('first_positive_start'),r.get('first_positive_vs_announced_seconds'),r.get('first_positive_vs_publication_seconds'),r['status'])
