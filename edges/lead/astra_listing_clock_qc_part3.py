"""Third bounded listing-clock audit; source schedule and first archived activity only."""
from listing_clock_qc import check,stamp,fetch
import json,concurrent.futures as cf
from pathlib import Path
cases=[
('SANDUSDT','8b3ba539a3f94dd59bc37e50c6b3a703','2020-08-14T13:00:00Z','scheduled'),
('UNIUSDT','64d3dbe17d114c24b6c0007f48459f5f','2020-09-17T03:00:00Z','scheduled'),
('SUSHIUSDT','ac34042b96d04b5e8464613f27567353','2020-09-01T11:00:00Z','scheduled'),
('AXSUSDT','59f5b651e9e94a969fd50062d3151f69','2020-11-04T13:00:00Z','scheduled'),
('GALAUSDT','e01f0f9ff68c4150b7fb6ee2fcd5159b','2021-09-13T06:00:00Z','scheduled'),
('ICPUSDT','4fa91d953fd0484ab9a48cca0a41c192','2021-05-11T01:00:00Z','scheduled'),
('ONEUSDT','360028844491','2019-06-01T04:00:00Z','scheduled'),
('DYDXUSDT','f932763eb4854916b8456497ccd8ff88','2021-09-09T02:00:00Z','scheduled'),
('APEUSDT','089704e00ad1473dac72bf7bb9a5ce89','2022-03-17T14:30:00Z','scheduled'),
('APTUSDT','1139c7e87dd84664abb62f73c5e1dea2','2022-10-19T01:00:00Z','scheduled'),
('LUNAUSDT','8f29b7ce15ab47d7a53975010635aa02','2020-08-21T10:00:00Z','scheduled_old_luna'),
('OPUSDT','e16f9c0d30834449bc5b25c39ca80846','2022-06-01T08:00:00Z','revised_scheduled'),
]
op_extra=['5071ca5162df4f5696f93df1dacd260a','c90bbf2533dc47c481199144670034af','f65682e37385495ebe4a93264864a8dd']
codes=sorted(set([x[1] for x in cases]+op_extra))
with cf.ThreadPoolExecutor(max_workers=4) as p:src=dict(zip(codes,p.map(fetch,codes)))
with cf.ThreadPoolExecutor(max_workers=4) as p:rows=list(p.map(check,cases))
for r in rows:
 pub=src[r['article_code']].get('publication_utc');r.update(publication_utc=pub,first_positive_vs_publication_seconds=(stamp(r['first_positive_start'])-stamp(pub)).total_seconds() if pub and r.get('first_positive_start') else None,review_state='draft',actual_listing_utc=None,known_at=None)
 if r['symbol']=='LUNAUSDT':r['note']='This is original Terra LUNA 2020, now LUNC identity, NOT new LUNA May2022. Source explicitly USDT separately from BTC/BNB/BUSD.'
 if r['symbol']=='OPUSDT':r['note']='Original 04:00 start moved to 06:00 and then 08:00; later deposit credit issue fixed 11:10 according to official notice; do not equate first print with individual fill.'
out={'state':'source metadata and first positive archived bar, no returns, credit or membership','sources':src,'rows':rows}
Path('listing_clock_qc_part3.json').write_text(json.dumps(out,indent=2)+'\n')
for r in rows:print(r['symbol'],r['publication_utc'],r.get('first_positive_start'),r.get('first_positive_vs_announced_seconds'),r.get('first_positive_vs_publication_seconds'),r['status'])
