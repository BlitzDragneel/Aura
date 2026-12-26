"""Tenth bounded listing-clock audit; source schedule and first archived activity only."""
from listing_clock_qc import check,stamp,fetch
import json,concurrent.futures as cf
from pathlib import Path
cases=[('TONUSDT','abba626aa0974b828f91c166bdc12afd','2024-08-08T10:00:00Z','scheduled')]
codes=sorted(set([x[1] for x in cases]))
with cf.ThreadPoolExecutor(max_workers=4) as p:src=dict(zip(codes,p.map(fetch,codes)))
with cf.ThreadPoolExecutor(max_workers=4) as p:rows=list(p.map(check,cases))
for r in rows:
 pub=src[r['article_code']].get('publication_utc');r.update(publication_utc=pub,first_positive_vs_publication_seconds=(stamp(r['first_positive_start'])-stamp(pub)).total_seconds() if pub and r.get('first_positive_start') else None,review_state='draft',actual_listing_utc=None,known_at=None)
out={'state':'source metadata and first positive archived bar, no returns, credit or membership','sources':src,'rows':rows}
Path('listing_clock_qc_part10.json').write_text(json.dumps(out,indent=2)+'\n')
for r in rows:print(r['symbol'],r['publication_utc'],r.get('first_positive_start'),r.get('first_positive_vs_announced_seconds'),r.get('first_positive_vs_publication_seconds'),r['status'])
