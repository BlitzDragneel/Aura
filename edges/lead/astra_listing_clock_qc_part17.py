"""Seventeenth bounded listing-clock audit; source schedule and first archived activity only."""
from listing_clock_qc import check,stamp,fetch
import json,concurrent.futures as cf
from pathlib import Path
cases=[('BNBUSDT', '115002584432', None, 'now_available'), ('ICXUSDT', '360004753992', '2018-06-13T08:00:00Z', 'scheduled'), ('HOTUSDT', '360023982571', '2019-02-18T10:00:00Z', 'scheduled'), ('1000SATSUSDT', '67d516a4ecec4c3ca17760d9afe04570', '2023-12-12T12:00:00Z', 'scheduled'), ('BONKUSDT', '1592b7a6ec9a408daf4b778f50ab1ca6', '2023-12-15T08:00:00Z', 'scheduled'), ('BOMEUSDT', 'bca0f355cf004367b90d7e48fee3470c', '2024-03-16T12:30:00Z', 'scheduled'), ('WIFUSDT', '90ad67fe5be7483ea058191bfde677e4', '2024-03-05T14:00:00Z', 'scheduled'), ('ETHFIUSDT', '043436c6551d4f67bf1565a253039b39', '2024-03-18T12:00:00Z', 'scheduled'), ('NOTUSDT', 'b78921ecf7c94e50973850fc47f497b9', '2024-05-16T12:00:00Z', 'scheduled'), ('ENAUSDT', '6c216f219f0e42adb1849759dee3fbd9', '2024-04-02T08:00:00Z', 'scheduled'), ('JUPUSDT', '7b5c643c3d8a4c9a9d443b1ceefb0015', '2024-01-31T15:30:00Z', 'scheduled')]
codes=sorted(set([x[1] for x in cases]))
with cf.ThreadPoolExecutor(max_workers=4) as p:src=dict(zip(codes,p.map(fetch,codes)))
with cf.ThreadPoolExecutor(max_workers=4) as p:rows=list(p.map(check,cases))
for r in rows:
 pub=src[r['article_code']].get('publication_utc');r.update(publication_utc=pub,first_positive_vs_publication_seconds=(stamp(r['first_positive_start'])-stamp(pub)).total_seconds() if pub and r.get('first_positive_start') else None,review_state='draft',actual_listing_utc=None,known_at=None)
out={'state':'source metadata and first positive archived bar, no returns, credit or membership','sources':src,'rows':rows}
Path('listing_clock_qc_part17.json').write_text(json.dumps(out,indent=2)+'\n')
for r in rows:print(r['symbol'],r['publication_utc'],r.get('first_positive_start'),r.get('first_positive_vs_announced_seconds'),r.get('first_positive_vs_publication_seconds'),r['status'])
