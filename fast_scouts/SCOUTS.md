# Fast scouts (15-minute candles, 4-hour horizon) — forward record

Updated 2026-12-26 22:01 UTC. Predictions so far: 5951; scored (horizon passed): 5801. Current models trained to 2026-11-03; historical rows may use earlier models. Every prediction is written before its outcome is known. Information only: no bot trades these.


Prospective paper markouts: prospective_fastup_summary.json (separate hashed model cohorts; no real fills).
| Scout | forward AUC | flagged calls | hit rate when flagged | base rate | paper P&L of flags after costs |
|---|---|---|---|---|---|
| UpScout | 0.629 | 82 | 46.3% | 11.2% | +73 bp/trade |
| DownScout | 0.663 | 87 | 33.3% | 16.3% | -55 bp/trade |

Skill is real only if forward AUC stays above 0.55 and flagged hit rates stay above the base rate over hundreds of scored calls (history: UpScout AUC 0.61, DownScout 0.57 in 2025–26).

## Latest call (2026-12-26T21:45 UTC)

| coin | P(up move 4h) | P(down move 4h) | P(trend turns up) | P(trend turns down) | flags |
|---|---|---|---|---|---|
| HBARUSDT | 14% | 13% | 27% | 0% |  |
| WIFUSDT | 12% | 11% | 31% | 0% |  |
| UNIUSDT | 10% | 10% | 0% | 24% |  |
| OPUSDT | 10% | 10% | 27% | 0% |  |
| ADAUSDT | 9% | 11% | 29% | 0% |  |
| SUIUSDT | 9% | 10% | 26% | 0% |  |
| ATOMUSDT | 9% | 10% | 28% | 0% |  |
| AVAXUSDT | 9% | 10% | 23% | 0% |  |
| TIAUSDT | 9% | 9% | 25% | 0% |  |
| SEIUSDT | 9% | 9% | 25% | 0% |  |
| APTUSDT | 9% | 9% | 0% | 29% |  |
| NEARUSDT | 9% | 10% | 0% | 32% |  |
| BNBUSDT | 8% | 9% | 21% | 0% |  |
| TRXUSDT | 8% | 10% | 0% | 29% |  |
| SOLUSDT | 8% | 10% | 24% | 0% |  |
| XRPUSDT | 8% | 9% | 23% | 0% |  |
| ETCUSDT | 8% | 9% | 0% | 30% |  |
| LTCUSDT | 8% | 9% | 0% | 28% |  |
| BCHUSDT | 8% | 8% | 20% | 0% |  |
| LINKUSDT | 8% | 9% | 24% | 0% |  |
| DOTUSDT | 8% | 11% | 26% | 0% |  |
| ETHUSDT | 8% | 9% | 22% | 0% |  |
| ARBUSDT | 8% | 9% | 24% | 0% |  |
| 1000PEPEUSDT | 7% | 9% | 23% | 0% |  |
| XLMUSDT | 7% | 12% | 25% | 0% |  |
| INJUSDT | 7% | 9% | 0% | 32% |  |
| FILUSDT | 7% | 9% | 0% | 32% |  |
| DOGEUSDT | 7% | 10% | 25% | 0% |  |
| AAVEUSDT | 7% | 9% | 23% | 0% |  |
| BTCUSDT | 7% | 9% | 22% | 0% |  |
