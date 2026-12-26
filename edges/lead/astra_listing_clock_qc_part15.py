"""Fifteenth bounded listing-clock audit; source schedule and first archived activity only."""
from listing_clock_qc import check,stamp,fetch
import json,concurrent.futures as cf
from pathlib import Path
cases=[('CELRUSDT','360025709351','2019-03-25T04:00:00Z','scheduled'),('OGNUSDT','360038151092','2020-01-09T03:00:00Z','scheduled'),('ANKRUSDT','360031199591','2019-07-23T14:00:00Z','scheduled'),('TRBUSDT','7f123f69c0974aeb8c8e1b4effa8bd36','2020-08-29T07:00:00Z','scheduled'),('CFXUSDT','cd4d635399374a68ace90874ce8b9eb2','2021-03-29T11:00:00Z','scheduled'),('MASKUSDT','36bf2dc22d544ee09bc8760011bdebd3','2021-05-25T06:00:00Z','scheduled'),('SEIUSDT','fe281e1fa6e7493788969242995ba04a','2023-08-15T12:00:00Z','scheduled'),('ORDIUSDT','4bd64404aa384fe5a00e0f9b131035db','2023-11-07T10:00:00Z','scheduled'),('HBARUSDT','360034163312','2019-09-29T04:00:00Z','scheduled'),('COMPUSDT','9b7dd13b0a444f1ba9b8ab9c9e5148b4','2020-06-25T06:00:00Z','scheduled')]
codes=sorted(set([x[1] for x in cases]))
with cf.ThreadPoolExecutor(max_workers=4) as p:src=dict(zip(codes,p.map(fetch,codes)))
with cf.ThreadPoolExecutor(max_workers=4) as p:rows=list(p.map(check,cases))
for r in rows:
 pub=src[r['article_code']].get('publication_utc');r.update(publication_utc=pub,first_positive_vs_publication_seconds=(stamp(r['first_positive_start'])-stamp(pub)).total_seconds() if pub and r.get('first_positive_start') else None,review_state='draft',actual_listing_utc=None,known_at=None)
out={'state':'source metadata and first positive archived bar, no returns, credit or membership','sources':src,'rows':rows}
Path('listing_clock_qc_part15.json').write_text(json.dumps(out,indent=2)+'\n')
for r in rows:print(r['symbol'],r['publication_utc'],r.get('first_positive_start'),r.get('first_positive_vs_announced_seconds'),r.get('first_positive_vs_publication_seconds'),r['status'])
