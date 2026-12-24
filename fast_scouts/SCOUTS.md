# Fast scouts (15-minute candles, 4-hour horizon) — forward record

Updated 2026-12-24 20:10 UTC. Predictions so far: 4211; scored (horizon passed): 4091. Current models trained to 2026-11-03; historical rows may use earlier models. Every prediction is written before its outcome is known. Information only: no bot trades these.


Prospective paper markouts: prospective_fastup_summary.json (separate hashed model cohorts; no real fills).
| Scout | forward AUC | flagged calls | hit rate when flagged | base rate | paper P&L of flags after costs |
|---|---|---|---|---|---|
| UpScout | 0.657 | 80 | 47.5% | 12.4% | +80 bp/trade |
| DownScout | 0.619 | 87 | 33.3% | 17.3% | -55 bp/trade |

Skill is real only if forward AUC stays above 0.55 and flagged hit rates stay above the base rate over hundreds of scored calls (history: UpScout AUC 0.61, DownScout 0.57 in 2025–26).

## Latest call (2026-12-24T19:45 UTC)

| coin | P(up move 4h) | P(down move 4h) | P(trend turns up) | P(trend turns down) | flags |
|---|---|---|---|---|---|
| AAVEUSDT | 16% | 12% | 33% | 0% |  |
| FILUSDT | 15% | 12% | 39% | 0% | TURN↑ |
| ADAUSDT | 14% | 10% | 32% | 0% |  |
| TRXUSDT | 14% | 10% | 0% | 23% |  |
| SEIUSDT | 14% | 12% | 35% | 0% |  |
| XRPUSDT | 14% | 10% | 29% | 0% |  |
| BNBUSDT | 13% | 10% | 31% | 0% |  |
| XLMUSDT | 13% | 10% | 29% | 0% |  |
| BTCUSDT | 13% | 10% | 30% | 0% |  |
| ETCUSDT | 13% | 10% | 35% | 0% |  |
| HBARUSDT | 12% | 9% | 30% | 0% |  |
| BCHUSDT | 12% | 10% | 28% | 0% |  |
| DOTUSDT | 12% | 10% | 31% | 0% |  |
| WIFUSDT | 12% | 10% | 29% | 0% |  |
| LINKUSDT | 11% | 9% | 29% | 0% |  |
| AVAXUSDT | 11% | 9% | 28% | 0% |  |
| ETHUSDT | 11% | 9% | 31% | 0% |  |
| DOGEUSDT | 11% | 10% | 29% | 0% |  |
| 1000PEPEUSDT | 11% | 10% | 28% | 0% |  |
| APTUSDT | 11% | 9% | 29% | 0% |  |
| SOLUSDT | 11% | 9% | 27% | 0% |  |
| SUIUSDT | 11% | 9% | 28% | 0% |  |
| OPUSDT | 11% | 8% | 29% | 0% |  |
| LTCUSDT | 10% | 10% | 25% | 0% |  |
| UNIUSDT | 10% | 9% | 28% | 0% |  |
| ARBUSDT | 10% | 9% | 31% | 0% |  |
| NEARUSDT | 10% | 9% | 28% | 0% |  |
| TIAUSDT | 10% | 9% | 29% | 0% |  |
| INJUSDT | 10% | 8% | 28% | 0% |  |
| ATOMUSDT | 10% | 10% | 27% | 0% |  |
