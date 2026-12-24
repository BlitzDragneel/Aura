# Fast scouts (15-minute candles, 4-hour horizon) — forward record

Updated 2026-12-24 18:19 UTC. Predictions so far: 4151; scored (horizon passed): 4091. Current models trained to 2026-11-03; historical rows may use earlier models. Every prediction is written before its outcome is known. Information only: no bot trades these.


Prospective paper markouts: prospective_fastup_summary.json (separate hashed model cohorts; no real fills).
| Scout | forward AUC | flagged calls | hit rate when flagged | base rate | paper P&L of flags after costs |
|---|---|---|---|---|---|
| UpScout | 0.657 | 80 | 47.5% | 12.4% | +80 bp/trade |
| DownScout | 0.619 | 87 | 33.3% | 17.3% | -55 bp/trade |

Skill is real only if forward AUC stays above 0.55 and flagged hit rates stay above the base rate over hundreds of scored calls (history: UpScout AUC 0.61, DownScout 0.57 in 2025–26).

## Latest call (2026-12-24T18:00 UTC)

| coin | P(up move 4h) | P(down move 4h) | P(trend turns up) | P(trend turns down) | flags |
|---|---|---|---|---|---|
| XRPUSDT | 26% | 14% | 0% | 27% | UP |
| XLMUSDT | 25% | 14% | 0% | 25% | UP |
| BTCUSDT | 23% | 13% | 0% | 25% |  |
| HBARUSDT | 22% | 13% | 0% | 25% |  |
| BNBUSDT | 21% | 15% | 0% | 25% |  |
| AVAXUSDT | 21% | 16% | 0% | 24% |  |
| TRXUSDT | 20% | 11% | 0% | 22% |  |
| DOGEUSDT | 20% | 17% | 0% | 26% |  |
| LINKUSDT | 19% | 15% | 0% | 27% |  |
| ETHUSDT | 19% | 13% | 0% | 24% |  |
| APTUSDT | 19% | 15% | 0% | 24% |  |
| WIFUSDT | 19% | 14% | 0% | 25% |  |
| DOTUSDT | 18% | 19% | 0% | 26% |  |
| ETCUSDT | 18% | 17% | 29% | 0% |  |
| ADAUSDT | 18% | 15% | 0% | 24% |  |
| SOLUSDT | 18% | 13% | 0% | 24% |  |
| OPUSDT | 18% | 15% | 0% | 27% |  |
| FILUSDT | 17% | 19% | 29% | 0% |  |
| BCHUSDT | 17% | 15% | 0% | 27% |  |
| AAVEUSDT | 17% | 13% | 0% | 23% |  |
| TIAUSDT | 17% | 16% | 30% | 0% |  |
| UNIUSDT | 16% | 13% | 0% | 23% |  |
| SUIUSDT | 15% | 16% | 0% | 26% |  |
| 1000PEPEUSDT | 15% | 17% | 0% | 28% |  |
| SEIUSDT | 14% | 16% | 28% | 0% |  |
| NEARUSDT | 14% | 14% | 0% | 21% |  |
| LTCUSDT | 13% | 14% | 0% | 26% |  |
| INJUSDT | 13% | 8% | 27% | 0% |  |
| ATOMUSDT | 13% | 15% | 27% | 0% |  |
| ARBUSDT | 11% | 11% | 28% | 0% |  |
