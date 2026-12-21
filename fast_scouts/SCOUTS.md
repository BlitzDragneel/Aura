# Fast scouts (15-minute candles, 4-hour horizon) — forward record

Updated 2026-12-21 22:58 UTC. Predictions so far: 3799; scored (horizon passed): 3770. Current models trained to 2026-11-03; historical rows may use earlier models. Every prediction is written before its outcome is known. Information only: no bot trades these.


Prospective paper markouts: prospective_fastup_summary.json (separate hashed model cohorts; no real fills).
| Scout | forward AUC | flagged calls | hit rate when flagged | base rate | paper P&L of flags after costs |
|---|---|---|---|---|---|
| UpScout | 0.663 | 62 | 61.3% | 12.4% | +197 bp/trade |
| DownScout | 0.628 | 87 | 33.3% | 16.6% | -55 bp/trade |

Skill is real only if forward AUC stays above 0.55 and flagged hit rates stay above the base rate over hundreds of scored calls (history: UpScout AUC 0.61, DownScout 0.57 in 2025–26).

## Latest call (2026-12-21T22:30 UTC)

| coin | P(up move 4h) | P(down move 4h) | P(trend turns up) | P(trend turns down) | flags |
|---|---|---|---|---|---|
| FILUSDT | 21% | 16% | 0% | 31% |  |
| INJUSDT | 17% | 14% | 0% | 28% |  |
| ATOMUSDT | 17% | 14% | 0% | 28% |  |
| ADAUSDT | 16% | 14% | 29% | 0% |  |
| TIAUSDT | 16% | 14% | 0% | 29% |  |
| ETHUSDT | 16% | 15% | 0% | 29% |  |
| SOLUSDT | 16% | 14% | 0% | 29% |  |
| WIFUSDT | 16% | 13% | 0% | 28% |  |
| AVAXUSDT | 16% | 15% | 26% | 0% |  |
| LINKUSDT | 15% | 14% | 0% | 28% |  |
| ARBUSDT | 14% | 13% | 30% | 0% |  |
| LTCUSDT | 14% | 15% | 0% | 29% |  |
| SUIUSDT | 14% | 14% | 0% | 30% |  |
| HBARUSDT | 14% | 14% | 0% | 28% |  |
| ETCUSDT | 13% | 13% | 0% | 28% |  |
| BNBUSDT | 13% | 14% | 0% | 30% |  |
| XRPUSDT | 13% | 14% | 0% | 27% |  |
| UNIUSDT | 13% | 15% | 0% | 32% |  |
| DOTUSDT | 13% | 13% | 0% | 27% |  |
| APTUSDT | 13% | 14% | 0% | 31% |  |
| BTCUSDT | 13% | 13% | 0% | 28% |  |
| DOGEUSDT | 13% | 13% | 25% | 0% |  |
| OPUSDT | 12% | 13% | 30% | 0% |  |
| AAVEUSDT | 12% | 14% | 29% | 0% |  |
| XLMUSDT | 12% | 14% | 27% | 0% |  |
| SEIUSDT | 12% | 13% | 0% | 29% |  |
| TRXUSDT | 12% | 14% | 33% | 0% |  |
| NEARUSDT | 11% | 13% | 27% | 0% |  |
| BCHUSDT | 11% | 14% | 0% | 30% |  |
