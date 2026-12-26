"""Thirteenth bounded listing-clock audit; source schedule and first archived activity only."""
from listing_clock_qc import check,stamp,fetch
import json,concurrent.futures as cf
from pathlib import Path
cases=[('MANAUSDT','5fc9dbef7ab444eca29095666419ede4','2020-08-06T10:00:00Z','scheduled'),('STXUSDT','360035477851','2019-10-25T04:00:00Z','scheduled'),('BANDUSDT','360033446712','2019-09-18T12:00:00Z','scheduled'),('KAVAUSDT','360035508151','2019-10-25T02:00:00Z','scheduled'),('PEPEUSDT','f68a3bc6eb014ed9bacf1d6c71dc1134','2023-05-05T16:00:00Z','scheduled'),('SUIUSDT','0c5cae80f4ea42a79e9c92c1f7a25d6f','2023-05-03T12:15:00Z','scheduled')]
codes=sorted(set([x[1] for x in cases]))
with cf.ThreadPoolExecutor(max_workers=4) as p:src=dict(zip(codes,p.map(fetch,codes)))
with cf.ThreadPoolExecutor(max_workers=4) as p:rows=list(p.map(check,cases))
for r in rows:
 pub=src[r['article_code']].get('publication_utc');r.update(publication_utc=pub,first_positive_vs_publication_seconds=(stamp(r['first_positive_start'])-stamp(pub)).total_seconds() if pub and r.get('first_positive_start') else None,review_state='draft',actual_listing_utc=None,known_at=None)
out={'state':'source metadata and first positive archived bar, no returns, credit or membership','sources':src,'rows':rows}
Path('listing_clock_qc_part13.json').write_text(json.dumps(out,indent=2)+'\n')
for r in rows:print(r['symbol'],r['publication_utc'],r.get('first_positive_start'),r.get('first_positive_vs_announced_seconds'),r.get('first_positive_vs_publication_seconds'),r['status'])
