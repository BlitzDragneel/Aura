"""Nineteenth bounded listing-clock audit; source schedule and first archived activity only."""
from listing_clock_qc import check,stamp,fetch
import json,concurrent.futures as cf
from pathlib import Path
cases=[('FLOKIUSDT', 'f68a3bc6eb014ed9bacf1d6c71dc1134', '2023-05-05T16:00:00Z', 'scheduled'), ('GRTUSDT', '9a76f72a9a0843faa0859771f95eb8fc', '2020-12-17T20:30:00Z', 'scheduled'), ('JTOUSDT', '6282d0aaa23040b6a68c1b9ad9fc3e74', '2023-12-07T16:00:00Z', 'scheduled'), ('MAGICUSDT', 'd40748b0370b49a4a8fe46c73519005c', '2022-12-12T08:00:00Z', 'scheduled'), ('PENDLEUSDT', '56c9c5899f3747b2b9a0452450f5eb24', '2023-07-03T10:00:00Z', 'scheduled'), ('MEMEUSDT', 'b8163f2f29654c2eb758d576bef95515', '2023-11-03T08:00:00Z', 'scheduled'), ('HFTUSDT', '73d44e64598c446cb4ec2f83b776c2f0', '2022-11-07T13:00:00Z', 'scheduled'), ('HOOKUSDT', '3491fd71a33f4213ab2416c22c0e5629', '2022-12-01T14:30:00Z', 'scheduled')]
codes=sorted(set([x[1] for x in cases]))
with cf.ThreadPoolExecutor(max_workers=4) as p:src=dict(zip(codes,p.map(fetch,codes)))
with cf.ThreadPoolExecutor(max_workers=4) as p:rows=list(p.map(check,cases))
for r in rows:
 pub=src[r['article_code']].get('publication_utc');r.update(publication_utc=pub,first_positive_vs_publication_seconds=(stamp(r['first_positive_start'])-stamp(pub)).total_seconds() if pub and r.get('first_positive_start') else None,review_state='draft',actual_listing_utc=None,known_at=None)
out={'state':'source metadata and first positive archived bar, no returns, credit or membership','sources':src,'rows':rows}
Path('listing_clock_qc_part19.json').write_text(json.dumps(out,indent=2)+'\n')
for r in rows:print(r['symbol'],r['publication_utc'],r.get('first_positive_start'),r.get('first_positive_vs_announced_seconds'),r.get('first_positive_vs_publication_seconds'),r['status'])
