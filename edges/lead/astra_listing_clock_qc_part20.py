"""Twentieth bounded listing-clock audit; source schedule and first archived activity only."""
from listing_clock_qc import check,stamp,fetch
import json,concurrent.futures as cf
from pathlib import Path
cases=[('COWUSDT', '2faa229be2ba4b758bbeb1859f63ba36', '2024-11-06T12:00:00Z', 'scheduled'), ('MOVEUSDT', '8a585286abc547d293e269beeb6b9bf3', '2024-12-09T13:00:00Z', 'scheduled'), ('PENGUUSDT', 'b60b629a7396476ba3c3391b016074e1', '2024-12-17T14:00:00Z', 'scheduled'), ('VANAUSDT', 'f6c4a4567f5c42d2b0f632bfcdf89093', '2024-12-16T10:00:00Z', 'scheduled'), ('SUSDT', 'aec6fcbc84b749eeab6690e6bcac2f3d', '2025-01-16T08:00:00Z', 'migration_open'), ('CETUSUSDT', '2faa229be2ba4b758bbeb1859f63ba36', '2024-11-06T12:00:00Z', 'scheduled')]
codes=sorted(set([x[1] for x in cases]))
with cf.ThreadPoolExecutor(max_workers=4) as p:src=dict(zip(codes,p.map(fetch,codes)))
with cf.ThreadPoolExecutor(max_workers=4) as p:rows=list(p.map(check,cases))
for r in rows:
 pub=src[r['article_code']].get('publication_utc');r.update(publication_utc=pub,first_positive_vs_publication_seconds=(stamp(r['first_positive_start'])-stamp(pub)).total_seconds() if pub and r.get('first_positive_start') else None,review_state='draft',actual_listing_utc=None,known_at=None)
for r in rows:
 if r['symbol']=='SUSDT':r['note']='Sonic S is FTM successor fixed 1:1, not Sonic SVM SONIC; first S pair evidence only, no new identity or credit inference.'
out={'state':'source metadata and first positive archived bar, no returns, credit or membership','sources':src,'rows':rows}
Path('listing_clock_qc_part20.json').write_text(json.dumps(out,indent=2)+'\n')
for r in rows:print(r['symbol'],r['publication_utc'],r.get('first_positive_start'),r.get('first_positive_vs_announced_seconds'),r.get('first_positive_vs_publication_seconds'),r['status'])
