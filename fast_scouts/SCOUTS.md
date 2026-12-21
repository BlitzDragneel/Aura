# Fast scouts (15-minute candles, 4-hour horizon) — forward record

Updated 2026-12-21 06:27 UTC. Predictions so far: 3741; scored (horizon passed): 3712. Current models trained to 2026-11-03; historical rows may use earlier models. Every prediction is written before its outcome is known. Information only: no bot trades these.


Prospective paper markouts: prospective_fastup_summary.json (separate hashed model cohorts; no real fills).
| Scout | forward AUC | flagged calls | hit rate when flagged | base rate | paper P&L of flags after costs |
|---|---|---|---|---|---|
| UpScout | 0.668 | 61 | 62.3% | 12.5% | +201 bp/trade |
| DownScout | 0.630 | 87 | 33.3% | 16.3% | -55 bp/trade |

Skill is real only if forward AUC stays above 0.55 and flagged hit rates stay above the base rate over hundreds of scored calls (history: UpScout AUC 0.61, DownScout 0.57 in 2025–26).

## Latest call (2026-12-21T06:00 UTC)

| coin | P(up move 4h) | P(down move 4h) | P(trend turns up) | P(trend turns down) | flags |
|---|---|---|---|---|---|
| APTUSDT | 22% | 14% | 0% | 29% |  |
| OPUSDT | 21% | 13% | 0% | 25% |  |
| XLMUSDT | 19% | 15% | 32% | 0% |  |
| INJUSDT | 19% | 13% | 0% | 26% |  |
| TRXUSDT | 19% | 14% | 28% | 0% |  |
| TIAUSDT | 18% | 14% | 0% | 28% |  |
| DOTUSDT | 18% | 14% | 31% | 0% |  |
| AAVEUSDT | 18% | 13% | 0% | 27% |  |
| ATOMUSDT | 17% | 12% | 32% | 0% |  |
| UNIUSDT | 17% | 14% | 0% | 27% |  |
| LINKUSDT | 17% | 14% | 0% | 27% |  |
| SEIUSDT | 17% | 13% | 0% | 24% |  |
| WIFUSDT | 17% | 12% | 33% | 0% |  |
| HBARUSDT | 16% | 16% | 31% | 0% |  |
| AVAXUSDT | 16% | 13% | 0% | 25% |  |
| NEARUSDT | 15% | 11% | 0% | 25% |  |
| FILUSDT | 15% | 15% | 28% | 0% |  |
| BNBUSDT | 14% | 13% | 29% | 0% |  |
| SUIUSDT | 14% | 13% | 0% | 29% |  |
| BCHUSDT | 14% | 14% | 29% | 0% |  |
| BTCUSDT | 14% | 13% | 28% | 0% |  |
| ETCUSDT | 13% | 12% | 0% | 26% |  |
| ETHUSDT | 13% | 12% | 26% | 0% |  |
| SOLUSDT | 13% | 11% | 0% | 24% |  |
| XRPUSDT | 12% | 11% | 27% | 0% |  |
| ADAUSDT | 12% | 13% | 28% | 0% |  |
| DOGEUSDT | 11% | 11% | 0% | 28% |  |
| LTCUSDT | 11% | 14% | 26% | 0% |  |
| ARBUSDT | 11% | 11% | 0% | 29% |  |
