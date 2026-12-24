# Fast scouts (15-minute candles, 4-hour horizon) — forward record

Updated 2026-12-24 23:01 UTC. Predictions so far: 4331; scored (horizon passed): 4181. Current models trained to 2026-11-03; historical rows may use earlier models. Every prediction is written before its outcome is known. Information only: no bot trades these.


Prospective paper markouts: prospective_fastup_summary.json (separate hashed model cohorts; no real fills).
| Scout | forward AUC | flagged calls | hit rate when flagged | base rate | paper P&L of flags after costs |
|---|---|---|---|---|---|
| UpScout | 0.649 | 82 | 46.3% | 12.2% | +73 bp/trade |
| DownScout | 0.617 | 87 | 33.3% | 17.7% | -55 bp/trade |

Skill is real only if forward AUC stays above 0.55 and flagged hit rates stay above the base rate over hundreds of scored calls (history: UpScout AUC 0.61, DownScout 0.57 in 2025–26).

## Latest call (2026-12-24T22:45 UTC)

| coin | P(up move 4h) | P(down move 4h) | P(trend turns up) | P(trend turns down) | flags |
|---|---|---|---|---|---|
| BTCUSDT | 15% | 12% | 0% | 28% |  |
| BNBUSDT | 14% | 13% | 0% | 24% |  |
| XRPUSDT | 13% | 12% | 0% | 26% |  |
| SUIUSDT | 13% | 13% | 0% | 26% |  |
| XLMUSDT | 12% | 11% | 0% | 27% |  |
| WIFUSDT | 12% | 11% | 0% | 23% |  |
| DOGEUSDT | 12% | 13% | 0% | 24% |  |
| ETCUSDT | 12% | 13% | 0% | 22% |  |
| LTCUSDT | 12% | 12% | 0% | 26% |  |
| BCHUSDT | 11% | 11% | 0% | 25% |  |
| INJUSDT | 11% | 12% | 0% | 23% |  |
| ATOMUSDT | 11% | 13% | 0% | 22% |  |
| TIAUSDT | 11% | 12% | 0% | 27% |  |
| SOLUSDT | 11% | 11% | 0% | 28% |  |
| FILUSDT | 11% | 10% | 0% | 20% |  |
| HBARUSDT | 11% | 10% | 0% | 24% |  |
| AAVEUSDT | 10% | 11% | 0% | 24% |  |
| ETHUSDT | 10% | 11% | 0% | 25% |  |
| TRXUSDT | 10% | 13% | 25% | 0% |  |
| DOTUSDT | 10% | 11% | 23% | 0% |  |
| NEARUSDT | 10% | 11% | 0% | 27% |  |
| LINKUSDT | 10% | 11% | 0% | 26% |  |
| AVAXUSDT | 9% | 10% | 0% | 25% |  |
| ARBUSDT | 9% | 10% | 0% | 26% |  |
| ADAUSDT | 9% | 10% | 0% | 21% |  |
| SEIUSDT | 9% | 11% | 0% | 26% |  |
| APTUSDT | 8% | 10% | 0% | 21% |  |
| OPUSDT | 8% | 10% | 0% | 20% |  |
| 1000PEPEUSDT | 7% | 10% | 0% | 22% |  |
| UNIUSDT | 7% | 10% | 0% | 22% |  |
