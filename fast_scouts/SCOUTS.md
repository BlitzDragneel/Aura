# Fast scouts (15-minute candles, 4-hour horizon) — forward record

Updated 2026-12-27 00:01 UTC. Predictions so far: 6041; scored (horizon passed): 5891. Current models trained to 2026-11-03; historical rows may use earlier models. Every prediction is written before its outcome is known. Information only: no bot trades these.


Prospective paper markouts: prospective_fastup_summary.json (separate hashed model cohorts; no real fills).
| Scout | forward AUC | flagged calls | hit rate when flagged | base rate | paper P&L of flags after costs |
|---|---|---|---|---|---|
| UpScout | 0.633 | 82 | 46.3% | 11.0% | +73 bp/trade |
| DownScout | 0.668 | 87 | 33.3% | 16.0% | -55 bp/trade |

Skill is real only if forward AUC stays above 0.55 and flagged hit rates stay above the base rate over hundreds of scored calls (history: UpScout AUC 0.61, DownScout 0.57 in 2025–26).

## Latest call (2026-12-26T23:45 UTC)

| coin | P(up move 4h) | P(down move 4h) | P(trend turns up) | P(trend turns down) | flags |
|---|---|---|---|---|---|
| NEARUSDT | 13% | 12% | 0% | 32% |  |
| UNIUSDT | 12% | 11% | 0% | 29% |  |
| TRXUSDT | 11% | 10% | 26% | 0% |  |
| OPUSDT | 10% | 10% | 23% | 0% |  |
| BNBUSDT | 9% | 10% | 22% | 0% |  |
| WIFUSDT | 9% | 9% | 25% | 0% |  |
| HBARUSDT | 9% | 10% | 24% | 0% |  |
| AVAXUSDT | 9% | 10% | 0% | 22% |  |
| AAVEUSDT | 9% | 10% | 0% | 32% |  |
| BCHUSDT | 9% | 9% | 20% | 0% |  |
| ADAUSDT | 8% | 10% | 26% | 0% |  |
| LTCUSDT | 8% | 9% | 22% | 0% |  |
| INJUSDT | 8% | 10% | 0% | 31% |  |
| SEIUSDT | 8% | 9% | 0% | 26% |  |
| BTCUSDT | 8% | 10% | 20% | 0% |  |
| XRPUSDT | 8% | 10% | 22% | 0% |  |
| SOLUSDT | 8% | 10% | 24% | 0% |  |
| FILUSDT | 8% | 9% | 26% | 0% |  |
| ETHUSDT | 8% | 10% | 21% | 0% |  |
| ETCUSDT | 8% | 9% | 25% | 0% |  |
| APTUSDT | 8% | 9% | 23% | 0% |  |
| SUIUSDT | 8% | 10% | 23% | 0% |  |
| LINKUSDT | 7% | 8% | 22% | 0% |  |
| DOGEUSDT | 7% | 11% | 24% | 0% |  |
| XLMUSDT | 7% | 10% | 20% | 0% |  |
| TIAUSDT | 7% | 8% | 21% | 0% |  |
| ATOMUSDT | 7% | 10% | 21% | 0% |  |
| 1000PEPEUSDT | 7% | 9% | 22% | 0% |  |
| ARBUSDT | 6% | 8% | 0% | 27% |  |
| DOTUSDT | 6% | 10% | 19% | 0% |  |
