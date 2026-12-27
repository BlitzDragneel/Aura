# Fast scouts (15-minute candles, 4-hour horizon) — forward record

Updated 2026-12-27 06:01 UTC. Predictions so far: 6251; scored (horizon passed): 6101. Current models trained to 2026-11-03; historical rows may use earlier models. Every prediction is written before its outcome is known. Information only: no bot trades these.


Prospective paper markouts: prospective_fastup_summary.json (separate hashed model cohorts; no real fills).
| Scout | forward AUC | flagged calls | hit rate when flagged | base rate | paper P&L of flags after costs |
|---|---|---|---|---|---|
| UpScout | 0.637 | 82 | 46.3% | 10.7% | +73 bp/trade |
| DownScout | 0.666 | 87 | 33.3% | 15.8% | -55 bp/trade |

Skill is real only if forward AUC stays above 0.55 and flagged hit rates stay above the base rate over hundreds of scored calls (history: UpScout AUC 0.61, DownScout 0.57 in 2025–26).

## Latest call (2026-12-27T05:45 UTC)

| coin | P(up move 4h) | P(down move 4h) | P(trend turns up) | P(trend turns down) | flags |
|---|---|---|---|---|---|
| UNIUSDT | 12% | 13% | 0% | 26% |  |
| BNBUSDT | 8% | 8% | 0% | 22% |  |
| INJUSDT | 8% | 9% | 0% | 23% |  |
| XRPUSDT | 8% | 9% | 0% | 22% |  |
| ATOMUSDT | 8% | 10% | 0% | 26% |  |
| HBARUSDT | 8% | 9% | 19% | 0% |  |
| SOLUSDT | 8% | 8% | 0% | 23% |  |
| BCHUSDT | 8% | 8% | 0% | 22% |  |
| AAVEUSDT | 8% | 7% | 0% | 22% |  |
| APTUSDT | 8% | 9% | 22% | 0% |  |
| LTCUSDT | 7% | 9% | 22% | 0% |  |
| NEARUSDT | 7% | 8% | 21% | 0% |  |
| TRXUSDT | 7% | 7% | 0% | 17% |  |
| ADAUSDT | 7% | 8% | 0% | 23% |  |
| 1000PEPEUSDT | 7% | 8% | 19% | 0% |  |
| DOGEUSDT | 7% | 9% | 0% | 24% |  |
| SEIUSDT | 7% | 8% | 0% | 22% |  |
| LINKUSDT | 6% | 6% | 0% | 23% |  |
| WIFUSDT | 6% | 8% | 0% | 22% |  |
| AVAXUSDT | 6% | 7% | 16% | 0% |  |
| FILUSDT | 6% | 7% | 0% | 25% |  |
| SUIUSDT | 6% | 8% | 0% | 23% |  |
| TIAUSDT | 6% | 7% | 0% | 23% |  |
| XLMUSDT | 6% | 8% | 19% | 0% |  |
| ETCUSDT | 6% | 8% | 0% | 21% |  |
| OPUSDT | 6% | 8% | 20% | 0% |  |
| DOTUSDT | 6% | 7% | 0% | 24% |  |
| ARBUSDT | 6% | 8% | 19% | 0% |  |
| BTCUSDT | 5% | 6% | 17% | 0% |  |
| ETHUSDT | 5% | 5% | 0% | 16% |  |
