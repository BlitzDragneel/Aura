"""Eighteenth bounded listing-clock audit; source schedule and first archived activity only."""
from listing_clock_qc import check,stamp,fetch
import json,concurrent.futures as cf
from pathlib import Path
cases=[('ACTUSDT', 'd16d96c136154680a6373225d592bca1', '2024-11-11T10:00:00Z', 'scheduled'), ('PNUTUSDT', 'd16d96c136154680a6373225d592bca1', '2024-11-11T10:00:00Z', 'scheduled'), ('THEUSDT', '7c06e61804694408b3401e0a380f954f', '2024-11-27T10:00:00Z', 'scheduled'), ('USUALUSDT', '6ee682ab593846d9be3e5cffcf7cfc8b', '2024-12-18T11:00:00Z', 'scheduled')]
codes=sorted(set([x[1] for x in cases]))
with cf.ThreadPoolExecutor(max_workers=4) as p:src=dict(zip(codes,p.map(fetch,codes)))
with cf.ThreadPoolExecutor(max_workers=4) as p:rows=list(p.map(check,cases))
for r in rows:
 pub=src[r['article_code']].get('publication_utc');r.update(publication_utc=pub,first_positive_vs_publication_seconds=(stamp(r['first_positive_start'])-stamp(pub)).total_seconds() if pub and r.get('first_positive_start') else None,review_state='draft',actual_listing_utc=None,known_at=None)
for r in rows:
 if r['symbol']=='USUALUSDT':
  r['status']='premarket_venue_mismatch_review';r['note']='First archived activity Nov19 10 is restricted pre-market, not announced regular spot Dec18 11. Quarantine as separate venue regime pending peer ruling; do not use this row to certify regular spot opening.'
out={'state':'three exact regular spot first-pair clocks and one pre-market/regular mismatch under review; no membership/returns','sources':src,'rows':rows}
Path('listing_clock_qc_part18.json').write_text(json.dumps(out,indent=2)+'\n')
for r in rows:print(r['symbol'],r['publication_utc'],r.get('first_positive_start'),r.get('first_positive_vs_announced_seconds'),r.get('first_positive_vs_publication_seconds'),r['status'])
