# Fast scouts (15-minute candles, 4-hour horizon) — forward record

Updated 2026-12-26 22:58 UTC. Predictions so far: 5981; scored (horizon passed): 5801. Current models trained to 2026-11-03; historical rows may use earlier models. Every prediction is written before its outcome is known. Information only: no bot trades these.


Prospective paper markouts: prospective_fastup_summary.json (separate hashed model cohorts; no real fills).
| Scout | forward AUC | flagged calls | hit rate when flagged | base rate | paper P&L of flags after costs |
|---|---|---|---|---|---|
| UpScout | 0.629 | 82 | 46.3% | 11.2% | +73 bp/trade |
| DownScout | 0.663 | 87 | 33.3% | 16.3% | -55 bp/trade |

Skill is real only if forward AUC stays above 0.55 and flagged hit rates stay above the base rate over hundreds of scored calls (history: UpScout AUC 0.61, DownScout 0.57 in 2025–26).

## Latest call (2026-12-26T22:30 UTC)

| coin | P(up move 4h) | P(down move 4h) | P(trend turns up) | P(trend turns down) | flags |
|---|---|---|---|---|---|
| UNIUSDT | 12% | 10% | 0% | 25% |  |
| AVAXUSDT | 12% | 12% | 28% | 0% |  |
| ADAUSDT | 12% | 12% | 30% | 0% |  |
| DOGEUSDT | 11% | 12% | 30% | 0% |  |
| WIFUSDT | 10% | 10% | 27% | 0% |  |
| OPUSDT | 10% | 10% | 26% | 0% |  |
| XRPUSDT | 10% | 11% | 25% | 0% |  |
| 1000PEPEUSDT | 10% | 10% | 29% | 0% |  |
| TRXUSDT | 10% | 10% | 27% | 0% |  |
| BCHUSDT | 10% | 9% | 23% | 0% |  |
| SUIUSDT | 10% | 11% | 28% | 0% |  |
| HBARUSDT | 10% | 9% | 24% | 0% |  |
| LINKUSDT | 10% | 11% | 26% | 0% |  |
| NEARUSDT | 10% | 9% | 0% | 26% |  |
| APTUSDT | 9% | 10% | 25% | 0% |  |
| SOLUSDT | 9% | 11% | 27% | 0% |  |
| LTCUSDT | 9% | 9% | 0% | 21% |  |
| ETCUSDT | 9% | 10% | 25% | 0% |  |
| SEIUSDT | 9% | 9% | 25% | 0% |  |
| ETHUSDT | 9% | 10% | 25% | 0% |  |
| FILUSDT | 9% | 10% | 25% | 0% |  |
| AAVEUSDT | 9% | 10% | 23% | 0% |  |
| BNBUSDT | 9% | 9% | 25% | 0% |  |
| INJUSDT | 9% | 9% | 0% | 24% |  |
| BTCUSDT | 8% | 10% | 25% | 0% |  |
| ATOMUSDT | 8% | 10% | 27% | 0% |  |
| XLMUSDT | 8% | 11% | 26% | 0% |  |
| DOTUSDT | 8% | 10% | 23% | 0% |  |
| TIAUSDT | 8% | 8% | 22% | 0% |  |
| ARBUSDT | 7% | 8% | 21% | 0% |  |
