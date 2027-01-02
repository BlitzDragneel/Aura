# ADAPTIVE-SELECT-02 — independent replication and account-day diagnostic

Frozen nine prior entry rules, unchanged strict and weak selectors from ADAPTIVE-SELECT-01. XRP/ADA/LINK August 2022–26 (new assets, same dates), BTC/ETH/SOL December 2022–25 (new dates; Dec2026 not assumed published). 135 monthly archive checksum matches, all nine folds valid. One warmup month then 3 training months; choose before held month. One trade per asset per 24h, equal-sized 1x sleeves, no leverage. Daily account marks include compounding per sleeve and modeled 10bp entry +10bp exit on entry notional; no withdrawals, funding or real account results.

| Group | Weak n | Net20 per setup | 100bp stress | Best account-day | Worst account-day | Days ≥20% |
| --- | ---: | ---: | ---: | ---: | ---: | ---: |
| New assets | 121 | −0.33230% | −1.13230% | +3.99451% | −3.68836% | 0/155 |
| New dates | 89 | +0.07495% | −0.72505% | +3.12126% | −3.56152% | 0/124 |

Strict selector chose zero trades across nine folds. Weak comparator combined 210 setups; mean about −0.160% net20, not a profitable replication; all 279 calendar days zero at ≥20%/60%. Different groups and dates are not all independent; do not extrapolate or multiply by leverage. Original August weak result did not survive. Dates and metrics captured before any promotion. Full result SHA 82afd85f8c4a30c68c6d278752effb7546139e412a773eb311418ac0a3a4cda0. No live orders or deployment.
