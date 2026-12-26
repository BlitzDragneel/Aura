"""Fifth bounded listing-clock audit; source schedule and first archived activity only."""
from listing_clock_qc import check,stamp,fetch
import json,concurrent.futures as cf
from pathlib import Path
cases=[
('LUNCUSDT','1e237033f63945d6b6acaf39f058d152','2022-09-09T08:00:00Z','post_fork_reset'),
('MKRUSDT','0948e020b7534a469f38ae95b0255782','2020-07-23T14:00:00Z','scheduled'),
('NANOUSDT','360026171531','2019-04-03T04:00:00Z','scheduled'),
('OMGUSDT','360026171531','2019-04-03T04:00:00Z','scheduled'),
('COCOSUSDT','360032374372','2019-08-21T11:00:00Z','scheduled'),
('STGUSDT','04619e62e3784dc09b17fea81ad4d0fd','2022-08-19T09:00:00Z','scheduled_network_note'),
('AGIXUSDT','d69904792a7a4d89aef5e96e81d104e8','2023-02-17T08:00:00Z','scheduled'),
('DARUSDT','28c68286fe9340cd97740774b4e13af9','2021-11-04T08:00:00Z','scheduled'),
('PEOPLEUSDT','52a591aab2a44b969187a00a15ca812e','2021-12-23T06:00:00Z','scheduled_class_pending'),
('USTUSDT','43d0f0d01c6a42a7941c9ecd1a1ae94b','2021-12-24T08:00:00Z','scheduled_class_pending'),
('USTCUSDT','8ef61bec1227429a910877be141c5af3','2023-03-10T08:00:00Z','scheduled_class_pending'),
('BTCSTUSDT','ccc3db0c88734132b07ce4c2e02cf973','2021-01-13T06:00:00Z','scheduled_class_pending'),
]
codes=sorted(set([x[1] for x in cases]))
with cf.ThreadPoolExecutor(max_workers=4) as p:src=dict(zip(codes,p.map(fetch,codes)))
with cf.ThreadPoolExecutor(max_workers=4) as p:rows=list(p.map(check,cases))
for r in rows:
 pub=src[r['article_code']].get('publication_utc');r.update(publication_utc=pub,first_positive_vs_publication_seconds=(stamp(r['first_positive_start'])-stamp(pub)).total_seconds() if pub and r.get('first_positive_start') else None,review_state='draft',actual_listing_utc=None,known_at=None)
 if r['symbol'] in {'LUNCUSDT': 'Official USDT listing source Sept 9; reset identity according to peer ruling, not cross-gap continuation of old LUNA.', 'PEOPLEUSDT': 'Class remains pending: original notice describes failed fundraising and token redemption at 1,000,000 PEOPLE per ETH, no other rights/utility. No claim of fixed ETH backing or eligible class.', 'USTUSDT': 'Class pending: original listing explicitly describes algorithmic USD stablecoin; later amendment concerns SPELL deposit networks.', 'USTCUSDT': 'Class pending: relisted USDT pair after depeg; current listing alone does not resolve stablecoin class.', 'BTCSTUSDT': 'Class pending: source describes Bitcoin hashrate collateral, not a direct Bitcoin copy; no assumption of eligibility.', 'STGUSDT': 'Notice amended on listing date regarding supported networks, no stated opening time change; original vintage not proven.'}:r['note']={'LUNCUSDT': 'Official USDT listing source Sept 9; reset identity according to peer ruling, not cross-gap continuation of old LUNA.', 'PEOPLEUSDT': 'Class remains pending: original notice describes failed fundraising and token redemption at 1,000,000 PEOPLE per ETH, no other rights/utility. No claim of fixed ETH backing or eligible class.', 'USTUSDT': 'Class pending: original listing explicitly describes algorithmic USD stablecoin; later amendment concerns SPELL deposit networks.', 'USTCUSDT': 'Class pending: relisted USDT pair after depeg; current listing alone does not resolve stablecoin class.', 'BTCSTUSDT': 'Class pending: source describes Bitcoin hashrate collateral, not a direct Bitcoin copy; no assumption of eligibility.', 'STGUSDT': 'Notice amended on listing date regarding supported networks, no stated opening time change; original vintage not proven.'}[r['symbol']]
out={'state':'source metadata and first positive archived bar, no returns, credit or membership','sources':src,'rows':rows}
Path('listing_clock_qc_part5.json').write_text(json.dumps(out,indent=2)+'\n')
for r in rows:print(r['symbol'],r['publication_utc'],r.get('first_positive_start'),r.get('first_positive_vs_announced_seconds'),r.get('first_positive_vs_publication_seconds'),r['status'])
