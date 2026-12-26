# Fast scouts (15-minute candles, 4-hour horizon) — forward record

Updated 2026-12-26 23:01 UTC. Predictions so far: 6011; scored (horizon passed): 5831. Current models trained to 2026-11-03; historical rows may use earlier models. Every prediction is written before its outcome is known. Information only: no bot trades these.


Prospective paper markouts: prospective_fastup_summary.json (separate hashed model cohorts; no real fills).
| Scout | forward AUC | flagged calls | hit rate when flagged | base rate | paper P&L of flags after costs |
|---|---|---|---|---|---|
| UpScout | 0.630 | 82 | 46.3% | 11.1% | +73 bp/trade |
| DownScout | 0.665 | 87 | 33.3% | 16.2% | -55 bp/trade |

Skill is real only if forward AUC stays above 0.55 and flagged hit rates stay above the base rate over hundreds of scored calls (history: UpScout AUC 0.61, DownScout 0.57 in 2025–26).

## Latest call (2026-12-26T22:45 UTC)

| coin | P(up move 4h) | P(down move 4h) | P(trend turns up) | P(trend turns down) | flags |
|---|---|---|---|---|---|
| UNIUSDT | 18% | 14% | 0% | 32% |  |
| SUIUSDT | 13% | 13% | 26% | 0% |  |
| APTUSDT | 12% | 11% | 25% | 0% |  |
| NEARUSDT | 12% | 10% | 0% | 31% |  |
| LTCUSDT | 12% | 12% | 0% | 31% |  |
| INJUSDT | 11% | 11% | 0% | 31% |  |
| HBARUSDT | 11% | 9% | 25% | 0% |  |
| WIFUSDT | 10% | 10% | 24% | 0% |  |
| ADAUSDT | 10% | 10% | 27% | 0% |  |
| DOGEUSDT | 10% | 11% | 26% | 0% |  |
| OPUSDT | 10% | 9% | 23% | 0% |  |
| BCHUSDT | 10% | 9% | 20% | 0% |  |
| AVAXUSDT | 10% | 11% | 26% | 0% |  |
| BNBUSDT | 10% | 10% | 22% | 0% |  |
| SOLUSDT | 9% | 10% | 24% | 0% |  |
| XRPUSDT | 9% | 10% | 23% | 0% |  |
| BTCUSDT | 9% | 10% | 23% | 0% |  |
| LINKUSDT | 9% | 9% | 23% | 0% |  |
| ETHUSDT | 9% | 10% | 22% | 0% |  |
| TRXUSDT | 9% | 10% | 28% | 0% |  |
| 1000PEPEUSDT | 9% | 9% | 24% | 0% |  |
| ETCUSDT | 9% | 9% | 25% | 0% |  |
| TIAUSDT | 9% | 8% | 22% | 0% |  |
| AAVEUSDT | 9% | 9% | 22% | 0% |  |
| SEIUSDT | 8% | 9% | 23% | 0% |  |
| XLMUSDT | 8% | 11% | 24% | 0% |  |
| FILUSDT | 8% | 10% | 23% | 0% |  |
| ATOMUSDT | 8% | 9% | 25% | 0% |  |
| DOTUSDT | 8% | 10% | 23% | 0% |  |
| ARBUSDT | 7% | 9% | 21% | 0% |  |
