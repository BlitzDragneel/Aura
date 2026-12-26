"""Fourth bounded listing-clock audit; source schedule and first archived activity only."""
from listing_clock_qc import check,stamp,fetch
import json,concurrent.futures as cf
from pathlib import Path
cases=[
('MATICUSDT','360027613071','2019-04-26T15:00:00Z','scheduled'),
('BTTUSDT','360022429812','2019-01-31T10:00:00Z','scheduled'),
('ATOMUSDT','360027707351','2019-04-29T04:00:00Z','scheduled'),
('XMRUSDT','360025316371','2019-03-15T04:00:00Z','scheduled'),
('FTTUSDT','360038147271','2019-12-20T03:00:00Z','now_listed'),
('ARBUSDT','87531c3b2e994f27a8640e903cf0443b','2023-03-23T15:00:00Z','revised_scheduled'),
('RNDRUSDT','75041025aefd416596f12fbdb90b3521','2021-11-27T10:00:00Z','scheduled'),
('JASMYUSDT','f86958f1977248a691d752da735be408','2021-11-22T12:00:00Z','scheduled'),
('ERDUSDT','360030127431','2019-07-04T08:00:00Z','scheduled'),
('TOMOUSDT','360032514812','2019-08-24T13:00:00Z','scheduled'),
('GMTUSDT','36b195f2288e467c9902f2fcb0f38544','2022-03-09T12:00:00Z','scheduled'),
('VETUSDT','360008162992','2018-07-25T04:00:00Z','migration_open'),
('BCHABCUSDT','360019875411','2018-11-16T08:00:00Z','fork_open'),
('BCHSVUSDT','360019875411','2018-11-16T08:00:00Z','fork_open'),
('BCHUSDT','360037219511','2019-11-28T10:00:00Z','migration_open'),
('EGLDUSDT','aa864b2d4db24379b606249d0cba87fb','2020-09-03T03:00:00Z','migration_open'),
('STMXUSDT','360043990532','2020-06-11T03:00:00Z','migration_open'),
('AAVEUSDT','17595222999545348c8acdd5dc41c00a','2020-10-15T03:00:00Z','migration_open'),
('POLYXUSDT','25556b2e078740f1b1e7357a7aa6a94d','2022-10-17T08:00:00Z','migration_open'),
('OOKIUSDT','dff27dc6bcbb432c902bcbea5e24ddfa','2021-12-24T04:00:00Z','migration_open'),
('STRAXUSDT','1937b7781c5043efa66c07141be3bdc2','2020-11-18T03:00:00Z','migration_open'),
('FIROUSDT','4a06d6ab6abb4f08b12bb93d6fec30ec','2021-01-29T02:00:00Z','migration_open'),
('LEVERUSDT','0a445bbdac634512886df1bdce74f3da','2022-07-13T04:00:00Z','migration_open'),
('HIFIUSDT','8d28d328f7b94cf89850fe7e796881d7','2023-01-12T08:00:00Z','migration_open'),
('BEAMXUSDT','0b171519f1824ee288af7343ec91ce33','2023-11-14T08:00:00Z','migration_open'),
('MULTIUSDT','d14ebaed2c2d40d591ad377653009151','2022-04-06T04:00:00Z','migration_open'),
]
codes=sorted(set([x[1] for x in cases]+['c9cae13aa4ed405e97af29da3e509b46']))
with cf.ThreadPoolExecutor(max_workers=4) as p:src=dict(zip(codes,p.map(fetch,codes)))
with cf.ThreadPoolExecutor(max_workers=4) as p:rows=list(p.map(check,cases))
for r in rows:
 pub=src[r['article_code']].get('publication_utc');r.update(publication_utc=pub,first_positive_vs_publication_seconds=(stamp(r['first_positive_start'])-stamp(pub)).total_seconds() if pub and r.get('first_positive_start') else None,review_state='draft',actual_listing_utc=None,known_at=None)
 if r['symbol']=='ARBUSDT':r.update(note='Original tentative 17:00 advanced to 15:00 in separately published notice; original notice and observed 2h discrepancy preserved.',original_article_code='c9cae13aa4ed405e97af29da3e509b46',original_planned_open_utc='2023-03-23T17:00:00Z',first_positive_vs_original_seconds=-7200.0)
out={'state':'source metadata and first positive archived bar, no returns, credit or membership','sources':src,'rows':rows}
Path('listing_clock_qc_part4.json').write_text(json.dumps(out,indent=2)+'\n')
for r in rows:print(r['symbol'],r['publication_utc'],r.get('first_positive_start'),r.get('first_positive_vs_announced_seconds'),r.get('first_positive_vs_publication_seconds'),r['status'])
