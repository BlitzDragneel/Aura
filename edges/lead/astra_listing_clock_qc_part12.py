"""Twelfth bounded listing-clock audit; source schedule and first archived activity only."""
from listing_clock_qc import check,stamp,fetch
import json,concurrent.futures as cf
from pathlib import Path
cases=[('WAVESUSDT','360022080831','2019-01-18T10:00:00Z','scheduled'),('ZECUSDT','360025239772','2019-03-21T04:00:00Z','scheduled'),('IOSTUSDT','360025595971','2019-03-22T04:00:00Z','scheduled'),('DASHUSDT','360025579892','2019-03-28T04:00:00Z','scheduled'),('THETAUSDT','360026266212','2019-04-10T04:00:00Z','scheduled'),('CHZUSDT','360033377831','2019-09-06T04:00:00Z','scheduled'),('RUNEUSDT','f306b7539bcc4f13a005a5a23f622905','2020-09-04T06:50:00Z','scheduled'),('SXPUSDT','fee761e58d684bc3a1c7fc11660ab596','2020-07-20T12:00:00Z','scheduled'),('INJUSDT','34b3a33d39f84f3abc08450acffdc672','2020-10-21T04:00:00Z','scheduled')]
codes=sorted(set([x[1] for x in cases]))
with cf.ThreadPoolExecutor(max_workers=4) as p:src=dict(zip(codes,p.map(fetch,codes)))
with cf.ThreadPoolExecutor(max_workers=4) as p:rows=list(p.map(check,cases))
for r in rows:
 pub=src[r['article_code']].get('publication_utc');r.update(publication_utc=pub,first_positive_vs_publication_seconds=(stamp(r['first_positive_start'])-stamp(pub)).total_seconds() if pub and r.get('first_positive_start') else None,review_state='draft',actual_listing_utc=None,known_at=None)
out={'state':'source metadata and first positive archived bar, no returns, credit or membership','sources':src,'rows':rows}
Path('listing_clock_qc_part12.json').write_text(json.dumps(out,indent=2)+'\n')
for r in rows:print(r['symbol'],r['publication_utc'],r.get('first_positive_start'),r.get('first_positive_vs_announced_seconds'),r.get('first_positive_vs_publication_seconds'),r['status'])
