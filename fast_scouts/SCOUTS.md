# Fast scouts (15-minute candles, 4-hour horizon) — forward record

Updated 2026-12-24 19:01 UTC. Predictions so far: 4181; scored (horizon passed): 4091. Current models trained to 2026-11-03; historical rows may use earlier models. Every prediction is written before its outcome is known. Information only: no bot trades these.


Prospective paper markouts: prospective_fastup_summary.json (separate hashed model cohorts; no real fills).
| Scout | forward AUC | flagged calls | hit rate when flagged | base rate | paper P&L of flags after costs |
|---|---|---|---|---|---|
| UpScout | 0.657 | 80 | 47.5% | 12.4% | +80 bp/trade |
| DownScout | 0.619 | 87 | 33.3% | 17.3% | -55 bp/trade |

Skill is real only if forward AUC stays above 0.55 and flagged hit rates stay above the base rate over hundreds of scored calls (history: UpScout AUC 0.61, DownScout 0.57 in 2025–26).

## Latest call (2026-12-24T18:45 UTC)

| coin | P(up move 4h) | P(down move 4h) | P(trend turns up) | P(trend turns down) | flags |
|---|---|---|---|---|---|
| XRPUSDT | 19% | 15% | 30% | 0% |  |
| TRXUSDT | 18% | 11% | 0% | 25% |  |
| XLMUSDT | 17% | 14% | 28% | 0% |  |
| ADAUSDT | 16% | 15% | 25% | 0% |  |
| BTCUSDT | 16% | 12% | 28% | 0% |  |
| BNBUSDT | 15% | 13% | 27% | 0% |  |
| WIFUSDT | 15% | 15% | 25% | 0% |  |
| LINKUSDT | 15% | 15% | 26% | 0% |  |
| APTUSDT | 15% | 15% | 26% | 0% |  |
| HBARUSDT | 14% | 12% | 28% | 0% |  |
| AVAXUSDT | 14% | 13% | 25% | 0% |  |
| SUIUSDT | 14% | 15% | 25% | 0% |  |
| ETHUSDT | 14% | 13% | 27% | 0% |  |
| BCHUSDT | 14% | 14% | 23% | 0% |  |
| DOGEUSDT | 14% | 15% | 26% | 0% |  |
| SEIUSDT | 14% | 15% | 27% | 0% |  |
| SOLUSDT | 13% | 13% | 25% | 0% |  |
| AAVEUSDT | 13% | 13% | 25% | 0% |  |
| FILUSDT | 13% | 13% | 27% | 0% |  |
| TIAUSDT | 13% | 12% | 26% | 0% |  |
| 1000PEPEUSDT | 13% | 13% | 24% | 0% |  |
| DOTUSDT | 13% | 12% | 26% | 0% |  |
| NEARUSDT | 13% | 12% | 27% | 0% |  |
| ETCUSDT | 12% | 12% | 26% | 0% |  |
| INJUSDT | 12% | 9% | 28% | 0% |  |
| UNIUSDT | 12% | 12% | 24% | 0% |  |
| OPUSDT | 11% | 12% | 25% | 0% |  |
| ARBUSDT | 10% | 11% | 26% | 0% |  |
| ATOMUSDT | 10% | 12% | 24% | 0% |  |
| LTCUSDT | 10% | 11% | 0% | 31% |  |
