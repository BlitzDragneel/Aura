# E188 Confirmation of E187b rule F0 (frozen) on unseen data
F0: at 03:00 New York (BTC/ETH: 04:00 UTC) if price is at least 0.25 ADR from the day's open, enter on that side, stop at the open,
exit at the day's close. Passed E187b (test +0.075 ADR, t 2.9; learn +0.054, t 2.2; 5 of 5 markets), after an amendment, as one of 9 rules.
Unseen: (a) BTCUSDT and ETHUSDT spot, Binance 1h, 2017-08..2019-12; (b) ETHUSDT perp 2020-01..2026-11 (moves with BTC, so weaker
evidence); (c) if Yahoo answers: oil CL=F, euro 6E=F, copper HG=F, silver SI=F, 1h, ~2.4 years (one polite request each).
Costs per round trip: crypto 3 bp of price (2017-19: 10 bp); CL 0.04, 6E 0.0001, HG 0.004, SI 0.03.
Robustness on known data, information only: BTC with 15m bars entering 15 minutes late; costs doubled; without the best 5% of trades.
Pass: (a)+(b)+(c) pooled mean > 0 with week-clustered t >= 2, group (a) > 0, and group (c) > 0 if available.
Pass -> daily paper ledger plus Astra's replication before any signal. Fail -> F0 goes to the paper ledger only.
