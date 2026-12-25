# Fast scouts (15-minute candles, 4-hour horizon) — forward record

Updated 2026-12-25 09:01 UTC. Predictions so far: 4661; scored (horizon passed): 4541. Current models trained to 2026-11-03; historical rows may use earlier models. Every prediction is written before its outcome is known. Information only: no bot trades these.


Prospective paper markouts: prospective_fastup_summary.json (separate hashed model cohorts; no real fills).
| Scout | forward AUC | flagged calls | hit rate when flagged | base rate | paper P&L of flags after costs |
|---|---|---|---|---|---|
| UpScout | 0.626 | 82 | 46.3% | 13.1% | +73 bp/trade |
| DownScout | 0.637 | 87 | 33.3% | 16.3% | -55 bp/trade |

Skill is real only if forward AUC stays above 0.55 and flagged hit rates stay above the base rate over hundreds of scored calls (history: UpScout AUC 0.61, DownScout 0.57 in 2025–26).

## Latest call (2026-12-25T08:45 UTC)

| coin | P(up move 4h) | P(down move 4h) | P(trend turns up) | P(trend turns down) | flags |
|---|---|---|---|---|---|
| BTCUSDT | 16% | 13% | 0% | 29% |  |
| SEIUSDT | 16% | 13% | 0% | 29% |  |
| ETHUSDT | 15% | 12% | 0% | 28% |  |
| XLMUSDT | 15% | 12% | 0% | 24% |  |
| BCHUSDT | 15% | 10% | 0% | 28% |  |
| BNBUSDT | 15% | 10% | 0% | 26% |  |
| TIAUSDT | 15% | 11% | 0% | 27% |  |
| TRXUSDT | 15% | 8% | 28% | 0% |  |
| LINKUSDT | 15% | 11% | 0% | 25% |  |
| SUIUSDT | 14% | 9% | 0% | 25% |  |
| ETCUSDT | 14% | 9% | 0% | 26% |  |
| AAVEUSDT | 14% | 11% | 0% | 27% |  |
| WIFUSDT | 14% | 11% | 0% | 28% |  |
| AVAXUSDT | 14% | 9% | 0% | 25% |  |
| SOLUSDT | 14% | 9% | 0% | 23% |  |
| DOTUSDT | 14% | 9% | 0% | 26% |  |
| ATOMUSDT | 13% | 10% | 0% | 27% |  |
| ADAUSDT | 13% | 8% | 0% | 24% |  |
| 1000PEPEUSDT | 13% | 8% | 0% | 22% |  |
| LTCUSDT | 13% | 7% | 0% | 18% |  |
| NEARUSDT | 13% | 8% | 0% | 24% |  |
| DOGEUSDT | 13% | 9% | 0% | 22% |  |
| APTUSDT | 12% | 8% | 0% | 23% |  |
| OPUSDT | 12% | 10% | 0% | 26% |  |
| FILUSDT | 12% | 8% | 0% | 22% |  |
| XRPUSDT | 12% | 8% | 0% | 22% |  |
| UNIUSDT | 12% | 7% | 0% | 22% |  |
| HBARUSDT | 11% | 8% | 23% | 0% |  |
| ARBUSDT | 10% | 9% | 0% | 21% |  |
| INJUSDT | 9% | 9% | 0% | 22% |  |
