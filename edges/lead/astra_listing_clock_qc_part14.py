"""Fourteenth bounded listing-clock audit; source schedule and first archived activity only."""
from listing_clock_qc import check,stamp,fetch
import json,concurrent.futures as cf
from pathlib import Path
cases=[('DOGSUSDT','fc967d5825774984829b96943a42fadf','2024-08-26T12:00:00Z','scheduled'),('POLUSDT','6a6de383727f4659a3050f7982e1620f','2024-09-13T10:00:00Z','scheduled'),('ENSUSDT','6dcf651bba03484b87666d49474f8c07','2021-11-10T07:00:00Z','scheduled'),('WLDUSDT','9bc08522433c44b1b0b9978d65c4f5e5','2023-07-24T09:00:00Z','scheduled'),('LDOUSDT','b76eb4e952a94959afb5964c32ddbb7a','2022-05-09T11:00:00Z','scheduled'),('XTZUSDT','360033775612','2019-09-24T11:00:00Z','scheduled'),('WINUSDT','360031456871','2019-08-01T10:00:00Z','scheduled'),('SNXUSDT','a1372c69cb3a4a8088247afdcf75a24b','2020-07-09T12:00:00Z','scheduled'),('CAKEUSDT','b769e0e2da5d46bb96c50f8e4fb03f23','2021-02-19T06:00:00Z','scheduled'),('ROSEUSDT','b01d4c42b5214cb49ee2a1d62c4648ff','2020-11-19T08:00:00Z','scheduled'),('ALICEUSDT','35c213a6b14f40d1a14376bfe9f417b1','2021-03-15T06:00:00Z','scheduled'),('TIAUSDT','4492f05f8b0e40f2a6dc9321aba0ba27','2023-10-31T16:00:00Z','scheduled')]
codes=sorted(set([x[1] for x in cases]))
with cf.ThreadPoolExecutor(max_workers=4) as p:src=dict(zip(codes,p.map(fetch,codes)))
with cf.ThreadPoolExecutor(max_workers=4) as p:rows=list(p.map(check,cases))
for r in rows:
 pub=src[r['article_code']].get('publication_utc');r.update(publication_utc=pub,first_positive_vs_publication_seconds=(stamp(r['first_positive_start'])-stamp(pub)).total_seconds() if pub and r.get('first_positive_start') else None,review_state='draft',actual_listing_utc=None,known_at=None)
out={'state':'source metadata and first positive archived bar, no returns, credit or membership','sources':src,'rows':rows}
Path('listing_clock_qc_part14.json').write_text(json.dumps(out,indent=2)+'\n')
for r in rows:print(r['symbol'],r['publication_utc'],r.get('first_positive_start'),r.get('first_positive_vs_announced_seconds'),r.get('first_positive_vs_publication_seconds'),r['status'])
