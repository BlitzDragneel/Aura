# Fast scouts (15-minute candles, 4-hour horizon) — forward record

Updated 2026-12-27 05:01 UTC. Predictions so far: 6221; scored (horizon passed): 6071. Current models trained to 2026-11-03; historical rows may use earlier models. Every prediction is written before its outcome is known. Information only: no bot trades these.


Prospective paper markouts: prospective_fastup_summary.json (separate hashed model cohorts; no real fills).
| Scout | forward AUC | flagged calls | hit rate when flagged | base rate | paper P&L of flags after costs |
|---|---|---|---|---|---|
| UpScout | 0.636 | 82 | 46.3% | 10.8% | +73 bp/trade |
| DownScout | 0.665 | 87 | 33.3% | 15.9% | -55 bp/trade |

Skill is real only if forward AUC stays above 0.55 and flagged hit rates stay above the base rate over hundreds of scored calls (history: UpScout AUC 0.61, DownScout 0.57 in 2025–26).

## Latest call (2026-12-27T04:45 UTC)

| coin | P(up move 4h) | P(down move 4h) | P(trend turns up) | P(trend turns down) | flags |
|---|---|---|---|---|---|
| UNIUSDT | 11% | 14% | 25% | 0% |  |
| TRXUSDT | 10% | 8% | 20% | 0% |  |
| 1000PEPEUSDT | 10% | 11% | 24% | 0% |  |
| SOLUSDT | 8% | 10% | 0% | 23% |  |
| BCHUSDT | 8% | 9% | 0% | 22% |  |
| WIFUSDT | 8% | 9% | 24% | 0% |  |
| BNBUSDT | 8% | 9% | 0% | 23% |  |
| ADAUSDT | 8% | 9% | 0% | 23% |  |
| APTUSDT | 8% | 9% | 26% | 0% |  |
| DOGEUSDT | 8% | 9% | 24% | 0% |  |
| HBARUSDT | 8% | 10% | 26% | 0% |  |
| ETCUSDT | 8% | 9% | 24% | 0% |  |
| XRPUSDT | 8% | 10% | 0% | 22% |  |
| ATOMUSDT | 8% | 11% | 24% | 0% |  |
| AVAXUSDT | 8% | 9% | 23% | 0% |  |
| NEARUSDT | 8% | 9% | 24% | 0% |  |
| XLMUSDT | 8% | 9% | 23% | 0% |  |
| AAVEUSDT | 7% | 8% | 0% | 20% |  |
| SEIUSDT | 7% | 9% | 0% | 22% |  |
| OPUSDT | 7% | 9% | 24% | 0% |  |
| SUIUSDT | 7% | 8% | 22% | 0% |  |
| INJUSDT | 7% | 9% | 0% | 23% |  |
| LTCUSDT | 7% | 10% | 26% | 0% |  |
| TIAUSDT | 7% | 8% | 0% | 24% |  |
| ARBUSDT | 7% | 9% | 23% | 0% |  |
| FILUSDT | 7% | 9% | 24% | 0% |  |
| DOTUSDT | 7% | 9% | 19% | 0% |  |
| LINKUSDT | 7% | 8% | 22% | 0% |  |
| BTCUSDT | 6% | 8% | 20% | 0% |  |
| ETHUSDT | 6% | 6% | 20% | 0% |  |
