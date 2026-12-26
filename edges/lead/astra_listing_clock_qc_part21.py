"""Twenty-first bounded listing-clock audit; source schedule and first archived activity only."""
from listing_clock_qc import check,stamp,fetch
import json,concurrent.futures as cf
from pathlib import Path
cases=[('YFIUSDT', 'a2e3970cd7334b659d426e547f7bcea0', '2020-08-10T12:00:00Z', 'scheduled'), ('SRMUSDT', '0ddf896b01a943819e8a5f04a2070fd9', '2020-08-11T13:30:00Z', 'scheduled'), ('REEFUSDT', 'fcf9a1563a0345869bf1898c888cc4ce', '2020-12-29T06:00:00Z', 'scheduled'), ('UNFIUSDT', 'c1d9156771ac4b519db015ca6eff3973', '2020-11-19T06:00:00Z', 'scheduled'), ('YFIIUSDT', 'ac34042b96d04b5e8464613f27567353', '2020-09-01T11:00:00Z', 'scheduled')]
codes=sorted(set([x[1] for x in cases]))
with cf.ThreadPoolExecutor(max_workers=4) as p:src=dict(zip(codes,p.map(fetch,codes)))
with cf.ThreadPoolExecutor(max_workers=4) as p:rows=list(p.map(check,cases))
for r in rows:
 pub=src[r['article_code']].get('publication_utc');r.update(publication_utc=pub,first_positive_vs_publication_seconds=(stamp(r['first_positive_start'])-stamp(pub)).total_seconds() if pub and r.get('first_positive_start') else None,review_state='draft',actual_listing_utc=None,known_at=None)
out={'state':'source metadata and first positive archived bar, no returns, credit or membership','sources':src,'rows':rows}
Path('listing_clock_qc_part21.json').write_text(json.dumps(out,indent=2)+'\n')
for r in rows:print(r['symbol'],r['publication_utc'],r.get('first_positive_start'),r.get('first_positive_vs_announced_seconds'),r.get('first_positive_vs_publication_seconds'),r['status'])
