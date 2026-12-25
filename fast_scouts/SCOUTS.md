# Fast scouts (15-minute candles, 4-hour horizon) — forward record

Updated 2026-12-25 09:25 UTC. Predictions so far: 4691; scored (horizon passed): 4541. Current models trained to 2026-11-03; historical rows may use earlier models. Every prediction is written before its outcome is known. Information only: no bot trades these.


Prospective paper markouts: prospective_fastup_summary.json (separate hashed model cohorts; no real fills).
| Scout | forward AUC | flagged calls | hit rate when flagged | base rate | paper P&L of flags after costs |
|---|---|---|---|---|---|
| UpScout | 0.626 | 82 | 46.3% | 13.1% | +73 bp/trade |
| DownScout | 0.637 | 87 | 33.3% | 16.3% | -55 bp/trade |

Skill is real only if forward AUC stays above 0.55 and flagged hit rates stay above the base rate over hundreds of scored calls (history: UpScout AUC 0.61, DownScout 0.57 in 2025–26).

## Latest call (2026-12-25T09:00 UTC)

| coin | P(up move 4h) | P(down move 4h) | P(trend turns up) | P(trend turns down) | flags |
|---|---|---|---|---|---|
| TRXUSDT | 16% | 11% | 24% | 0% |  |
| SEIUSDT | 15% | 12% | 0% | 28% |  |
| BTCUSDT | 15% | 12% | 0% | 26% |  |
| BNBUSDT | 14% | 11% | 0% | 25% |  |
| AAVEUSDT | 14% | 12% | 0% | 29% |  |
| ETHUSDT | 14% | 12% | 0% | 28% |  |
| ADAUSDT | 14% | 11% | 0% | 27% |  |
| BCHUSDT | 13% | 11% | 0% | 27% |  |
| SUIUSDT | 13% | 10% | 0% | 24% |  |
| LTCUSDT | 13% | 9% | 0% | 23% |  |
| DOTUSDT | 13% | 10% | 0% | 25% |  |
| AVAXUSDT | 13% | 10% | 0% | 24% |  |
| LINKUSDT | 12% | 10% | 0% | 24% |  |
| 1000PEPEUSDT | 12% | 10% | 0% | 24% |  |
| SOLUSDT | 12% | 10% | 0% | 24% |  |
| XLMUSDT | 12% | 10% | 0% | 21% |  |
| NEARUSDT | 12% | 9% | 0% | 24% |  |
| ATOMUSDT | 12% | 9% | 0% | 25% |  |
| WIFUSDT | 12% | 11% | 0% | 27% |  |
| DOGEUSDT | 12% | 9% | 0% | 22% |  |
| ETCUSDT | 11% | 10% | 0% | 22% |  |
| FILUSDT | 11% | 9% | 0% | 22% |  |
| UNIUSDT | 11% | 9% | 0% | 22% |  |
| TIAUSDT | 11% | 9% | 0% | 24% |  |
| OPUSDT | 11% | 10% | 0% | 25% |  |
| XRPUSDT | 10% | 10% | 0% | 21% |  |
| APTUSDT | 10% | 10% | 0% | 22% |  |
| HBARUSDT | 10% | 9% | 21% | 0% |  |
| INJUSDT | 8% | 10% | 0% | 23% |  |
| ARBUSDT | 8% | 9% | 0% | 21% |  |
