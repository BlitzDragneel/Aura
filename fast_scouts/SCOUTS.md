# Fast scouts (15-minute candles, 4-hour horizon) — forward record

Updated 2026-12-24 16:49 UTC. Predictions so far: 4121; scored (horizon passed): 4091. Current models trained to 2026-11-03; historical rows may use earlier models. Every prediction is written before its outcome is known. Information only: no bot trades these.


Prospective paper markouts: prospective_fastup_summary.json (separate hashed model cohorts; no real fills).
| Scout | forward AUC | flagged calls | hit rate when flagged | base rate | paper P&L of flags after costs |
|---|---|---|---|---|---|
| UpScout | 0.657 | 80 | 47.5% | 12.4% | +80 bp/trade |
| DownScout | 0.619 | 87 | 33.3% | 17.3% | -55 bp/trade |

Skill is real only if forward AUC stays above 0.55 and flagged hit rates stay above the base rate over hundreds of scored calls (history: UpScout AUC 0.61, DownScout 0.57 in 2025–26).

## Latest call (2026-12-24T16:30 UTC)

| coin | P(up move 4h) | P(down move 4h) | P(trend turns up) | P(trend turns down) | flags |
|---|---|---|---|---|---|
| BTCUSDT | 24% | 13% | 0% | 31% |  |
| XLMUSDT | 23% | 11% | 0% | 29% |  |
| XRPUSDT | 23% | 11% | 0% | 26% |  |
| HBARUSDT | 21% | 12% | 0% | 28% |  |
| TRXUSDT | 21% | 15% | 0% | 29% |  |
| WIFUSDT | 21% | 15% | 0% | 32% |  |
| BNBUSDT | 19% | 14% | 0% | 31% |  |
| ETHUSDT | 19% | 12% | 0% | 28% |  |
| AVAXUSDT | 19% | 10% | 0% | 27% |  |
| OPUSDT | 18% | 12% | 0% | 33% |  |
| SOLUSDT | 18% | 12% | 0% | 29% |  |
| ETCUSDT | 18% | 14% | 0% | 28% |  |
| DOTUSDT | 17% | 15% | 0% | 30% |  |
| SEIUSDT | 17% | 17% | 0% | 29% |  |
| LINKUSDT | 17% | 11% | 0% | 27% |  |
| ADAUSDT | 16% | 11% | 0% | 28% |  |
| APTUSDT | 16% | 9% | 0% | 26% |  |
| BCHUSDT | 16% | 14% | 0% | 27% |  |
| DOGEUSDT | 16% | 16% | 0% | 30% |  |
| TIAUSDT | 15% | 11% | 0% | 27% |  |
| FILUSDT | 15% | 13% | 0% | 27% |  |
| SUIUSDT | 15% | 14% | 0% | 29% |  |
| AAVEUSDT | 15% | 13% | 0% | 27% |  |
| UNIUSDT | 14% | 13% | 0% | 31% |  |
| LTCUSDT | 14% | 16% | 0% | 30% |  |
| INJUSDT | 14% | 8% | 0% | 29% |  |
| 1000PEPEUSDT | 14% | 16% | 0% | 31% |  |
| NEARUSDT | 14% | 14% | 0% | 30% |  |
| ATOMUSDT | 14% | 13% | 0% | 29% |  |
| ARBUSDT | 11% | 11% | 31% | 0% |  |
