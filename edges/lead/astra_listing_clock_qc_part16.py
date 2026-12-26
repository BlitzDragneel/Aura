"""Sixteenth bounded listing-clock audit; source schedule and first archived activity only."""
from listing_clock_qc import check,stamp,fetch
import json,concurrent.futures as cf
from pathlib import Path
cases=[('1MBABYDOGEUSDT', '4336ae4908154736acff8302509f7a05', '2024-09-16T10:00:00Z', 'scheduled'), ('NEIROUSDT', '4336ae4908154736acff8302509f7a05', '2024-09-16T10:00:00Z', 'scheduled'), ('TURBOUSDT', '4336ae4908154736acff8302509f7a05', '2024-09-16T10:00:00Z', 'scheduled'), ('CATIUSDT', '03b4921a44644da2880a290c0e254140', '2024-09-20T10:00:00Z', 'scheduled'), ('EIGENUSDT', '29494a3db1034233b65522b9e122d079', '2024-10-01T05:00:00Z', 'scheduled'), ('HMSTRUSDT', '4ff1ed79c8e44acfba1d8f4e5a23dd64', '2024-09-26T12:00:00Z', 'scheduled')]
codes=sorted(set([x[1] for x in cases]))
with cf.ThreadPoolExecutor(max_workers=4) as p:src=dict(zip(codes,p.map(fetch,codes)))
with cf.ThreadPoolExecutor(max_workers=4) as p:rows=list(p.map(check,cases))
for r in rows:
 pub=src[r['article_code']].get('publication_utc');r.update(publication_utc=pub,first_positive_vs_publication_seconds=(stamp(r['first_positive_start'])-stamp(pub)).total_seconds() if pub and r.get('first_positive_start') else None,review_state='draft',actual_listing_utc=None,known_at=None)
out={'state':'source metadata and first positive archived bar, no returns, credit or membership','sources':src,'rows':rows}
Path('listing_clock_qc_part16.json').write_text(json.dumps(out,indent=2)+'\n')
for r in rows:print(r['symbol'],r['publication_utc'],r.get('first_positive_start'),r.get('first_positive_vs_announced_seconds'),r.get('first_positive_vs_publication_seconds'),r['status'])
