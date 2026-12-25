# Fast scouts (15-minute candles, 4-hour horizon) — forward record

Updated 2026-12-25 16:47 UTC. Predictions so far: 4931; scored (horizon passed): 4781. Current models trained to 2026-11-03; historical rows may use earlier models. Every prediction is written before its outcome is known. Information only: no bot trades these.


Prospective paper markouts: prospective_fastup_summary.json (separate hashed model cohorts; no real fills).
| Scout | forward AUC | flagged calls | hit rate when flagged | base rate | paper P&L of flags after costs |
|---|---|---|---|---|---|
| UpScout | 0.609 | 82 | 46.3% | 13.0% | +73 bp/trade |
| DownScout | 0.654 | 87 | 33.3% | 16.7% | -55 bp/trade |

Skill is real only if forward AUC stays above 0.55 and flagged hit rates stay above the base rate over hundreds of scored calls (history: UpScout AUC 0.61, DownScout 0.57 in 2025–26).

## Latest call (2026-12-25T16:30 UTC)

| coin | P(up move 4h) | P(down move 4h) | P(trend turns up) | P(trend turns down) | flags |
|---|---|---|---|---|---|
| TIAUSDT | 11% | 9% | 28% | 0% |  |
| WIFUSDT | 11% | 9% | 28% | 0% |  |
| AAVEUSDT | 10% | 9% | 25% | 0% |  |
| TRXUSDT | 9% | 8% | 24% | 0% |  |
| OPUSDT | 9% | 8% | 27% | 0% |  |
| ETCUSDT | 9% | 8% | 24% | 0% |  |
| FILUSDT | 9% | 8% | 26% | 0% |  |
| LINKUSDT | 8% | 10% | 23% | 0% |  |
| 1000PEPEUSDT | 8% | 8% | 26% | 0% |  |
| ATOMUSDT | 8% | 8% | 21% | 0% |  |
| HBARUSDT | 8% | 8% | 23% | 0% |  |
| DOGEUSDT | 8% | 8% | 24% | 0% |  |
| LTCUSDT | 8% | 8% | 23% | 0% |  |
| SUIUSDT | 8% | 8% | 23% | 0% |  |
| BNBUSDT | 7% | 8% | 23% | 0% |  |
| ETHUSDT | 7% | 7% | 22% | 0% |  |
| DOTUSDT | 7% | 7% | 22% | 0% |  |
| SOLUSDT | 7% | 7% | 22% | 0% |  |
| XLMUSDT | 7% | 7% | 22% | 0% |  |
| BCHUSDT | 7% | 7% | 22% | 0% |  |
| SEIUSDT | 7% | 7% | 23% | 0% |  |
| BTCUSDT | 7% | 7% | 23% | 0% |  |
| ARBUSDT | 7% | 6% | 22% | 0% |  |
| XRPUSDT | 7% | 7% | 21% | 0% |  |
| AVAXUSDT | 7% | 7% | 21% | 0% |  |
| INJUSDT | 6% | 6% | 19% | 0% |  |
| ADAUSDT | 6% | 6% | 23% | 0% |  |
| UNIUSDT | 6% | 6% | 24% | 0% |  |
| APTUSDT | 6% | 6% | 19% | 0% |  |
| NEARUSDT | 6% | 6% | 22% | 0% |  |
