"""Seventh bounded listing-clock audit; source schedule and first archived activity only."""
from listing_clock_qc import check,stamp,fetch
import json,concurrent.futures as cf
from pathlib import Path
cases=[
('RAMPUSDT','a5da7668d80a407595a18c6b729fa55a','2021-03-22T09:00:00Z','scheduled'),
('VIDTUSDT','cb9af400adb64fb0a5f5cdccd001e615','2021-09-09T08:00:00Z','scheduled'),
('POLYUSDT','cb9af400adb64fb0a5f5cdccd001e615','2021-09-09T08:00:00Z','scheduled'),
('IDEXUSDT','cb9af400adb64fb0a5f5cdccd001e615','2021-09-09T08:00:00Z','scheduled'),
('OMNIUSDT','3954d04933da443ab539ca38616013de','2024-04-17T12:00:00Z','scheduled'),
('LITUSDT','2f63e7cee26b4560968c7eddf6297edb','2021-02-04T06:00:00Z','scheduled'),
('ERNUSDT','829faf920da247999d33700fb1068795','2021-06-22T06:00:00Z','scheduled'),
('AKROUSDT','8b5b5d37c34743b2a5f0d67bb4a0e1ef','2020-11-02T07:00:00Z','scheduled'),
('MCUSDT','3a60c4b165264424a5690807a30bd40a','2021-12-02T08:00:00Z','scheduled'),
('PLAUSDT','a84409552a2e4e5bb8f0a0459facd3bd','2021-11-23T06:00:00Z','scheduled'),
]
codes=sorted(set([x[1] for x in cases]))
with cf.ThreadPoolExecutor(max_workers=4) as p:src=dict(zip(codes,p.map(fetch,codes)))
with cf.ThreadPoolExecutor(max_workers=4) as p:rows=list(p.map(check,cases))
for r in rows:
 pub=src[r['article_code']].get('publication_utc');r.update(publication_utc=pub,first_positive_vs_publication_seconds=(stamp(r['first_positive_start'])-stamp(pub)).total_seconds() if pub and r.get('first_positive_start') else None,review_state='draft',actual_listing_utc=None,known_at=None)
out={'state':'source metadata and first positive archived bar, no returns, credit or membership','sources':src,'rows':rows}
Path('listing_clock_qc_part7.json').write_text(json.dumps(out,indent=2)+'\n')
for r in rows:print(r['symbol'],r['publication_utc'],r.get('first_positive_start'),r.get('first_positive_vs_announced_seconds'),r.get('first_positive_vs_publication_seconds'),r['status'])
