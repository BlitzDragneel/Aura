# Fast scouts (15-minute candles, 4-hour horizon) — forward record

Updated 2026-12-25 00:01 UTC. Predictions so far: 4361; scored (horizon passed): 4211. Current models trained to 2026-11-03; historical rows may use earlier models. Every prediction is written before its outcome is known. Information only: no bot trades these.


Prospective paper markouts: prospective_fastup_summary.json (separate hashed model cohorts; no real fills).
| Scout | forward AUC | flagged calls | hit rate when flagged | base rate | paper P&L of flags after costs |
|---|---|---|---|---|---|
| UpScout | 0.647 | 82 | 46.3% | 12.6% | +73 bp/trade |
| DownScout | 0.619 | 87 | 33.3% | 17.6% | -55 bp/trade |

Skill is real only if forward AUC stays above 0.55 and flagged hit rates stay above the base rate over hundreds of scored calls (history: UpScout AUC 0.61, DownScout 0.57 in 2025–26).

## Latest call (2026-12-24T23:45 UTC)

| coin | P(up move 4h) | P(down move 4h) | P(trend turns up) | P(trend turns down) | flags |
|---|---|---|---|---|---|
| XLMUSDT | 18% | 12% | 0% | 28% |  |
| BNBUSDT | 16% | 14% | 0% | 28% |  |
| BTCUSDT | 14% | 10% | 0% | 27% |  |
| XRPUSDT | 13% | 10% | 0% | 27% |  |
| LINKUSDT | 13% | 11% | 0% | 26% |  |
| LTCUSDT | 13% | 12% | 0% | 26% |  |
| BCHUSDT | 13% | 11% | 0% | 25% |  |
| HBARUSDT | 13% | 10% | 0% | 27% |  |
| SOLUSDT | 12% | 10% | 0% | 26% |  |
| AVAXUSDT | 12% | 11% | 0% | 27% |  |
| DOGEUSDT | 11% | 11% | 0% | 26% |  |
| APTUSDT | 10% | 10% | 0% | 24% |  |
| SUIUSDT | 10% | 10% | 0% | 25% |  |
| ADAUSDT | 10% | 10% | 0% | 26% |  |
| DOTUSDT | 10% | 11% | 0% | 25% |  |
| AAVEUSDT | 10% | 10% | 0% | 25% |  |
| ETCUSDT | 10% | 10% | 0% | 24% |  |
| FILUSDT | 10% | 11% | 0% | 24% |  |
| SEIUSDT | 9% | 11% | 0% | 24% |  |
| WIFUSDT | 9% | 9% | 0% | 26% |  |
| TRXUSDT | 9% | 11% | 24% | 0% |  |
| NEARUSDT | 9% | 9% | 0% | 23% |  |
| 1000PEPEUSDT | 9% | 11% | 0% | 24% |  |
| ETHUSDT | 9% | 10% | 0% | 24% |  |
| TIAUSDT | 9% | 9% | 0% | 24% |  |
| OPUSDT | 9% | 9% | 0% | 25% |  |
| ATOMUSDT | 9% | 11% | 0% | 26% |  |
| UNIUSDT | 8% | 10% | 0% | 24% |  |
| ARBUSDT | 8% | 9% | 0% | 24% |  |
| INJUSDT | 7% | 9% | 0% | 24% |  |
