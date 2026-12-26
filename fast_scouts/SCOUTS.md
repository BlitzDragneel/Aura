# Fast scouts (15-minute candles, 4-hour horizon) — forward record

Updated 2026-12-26 05:01 UTC. Predictions so far: 5381; scored (horizon passed): 5231. Current models trained to 2026-11-03; historical rows may use earlier models. Every prediction is written before its outcome is known. Information only: no bot trades these.


Prospective paper markouts: prospective_fastup_summary.json (separate hashed model cohorts; no real fills).
| Scout | forward AUC | flagged calls | hit rate when flagged | base rate | paper P&L of flags after costs |
|---|---|---|---|---|---|
| UpScout | 0.609 | 82 | 46.3% | 12.3% | +73 bp/trade |
| DownScout | 0.663 | 87 | 33.3% | 16.9% | -55 bp/trade |

Skill is real only if forward AUC stays above 0.55 and flagged hit rates stay above the base rate over hundreds of scored calls (history: UpScout AUC 0.61, DownScout 0.57 in 2025–26).

## Latest call (2026-12-26T04:45 UTC)

| coin | P(up move 4h) | P(down move 4h) | P(trend turns up) | P(trend turns down) | flags |
|---|---|---|---|---|---|
| TRXUSDT | 10% | 6% | 27% | 0% |  |
| AVAXUSDT | 8% | 10% | 25% | 0% |  |
| TIAUSDT | 7% | 7% | 24% | 0% |  |
| APTUSDT | 7% | 8% | 25% | 0% |  |
| HBARUSDT | 7% | 8% | 25% | 0% |  |
| NEARUSDT | 7% | 7% | 24% | 0% |  |
| ARBUSDT | 7% | 7% | 25% | 0% |  |
| OPUSDT | 7% | 7% | 25% | 0% |  |
| LINKUSDT | 7% | 8% | 24% | 0% |  |
| INJUSDT | 7% | 7% | 24% | 0% |  |
| SEIUSDT | 7% | 7% | 24% | 0% |  |
| DOGEUSDT | 7% | 8% | 26% | 0% |  |
| DOTUSDT | 7% | 8% | 25% | 0% |  |
| UNIUSDT | 7% | 7% | 24% | 0% |  |
| BTCUSDT | 6% | 7% | 23% | 0% |  |
| BCHUSDT | 6% | 8% | 24% | 0% |  |
| BNBUSDT | 6% | 7% | 24% | 0% |  |
| WIFUSDT | 6% | 7% | 24% | 0% |  |
| ETHUSDT | 6% | 7% | 23% | 0% |  |
| ETCUSDT | 6% | 7% | 23% | 0% |  |
| ATOMUSDT | 6% | 6% | 25% | 0% |  |
| ADAUSDT | 6% | 8% | 24% | 0% |  |
| FILUSDT | 6% | 7% | 23% | 0% |  |
| SUIUSDT | 6% | 7% | 23% | 0% |  |
| SOLUSDT | 6% | 7% | 23% | 0% |  |
| LTCUSDT | 6% | 6% | 23% | 0% |  |
| AAVEUSDT | 6% | 6% | 24% | 0% |  |
| XLMUSDT | 6% | 8% | 23% | 0% |  |
| 1000PEPEUSDT | 6% | 6% | 23% | 0% |  |
| XRPUSDT | 5% | 7% | 22% | 0% |  |
