# Fast scouts (15-minute candles, 4-hour horizon) — forward record

Updated 2026-12-25 15:01 UTC. Predictions so far: 4871; scored (horizon passed): 4751. Current models trained to 2026-11-03; historical rows may use earlier models. Every prediction is written before its outcome is known. Information only: no bot trades these.


Prospective paper markouts: prospective_fastup_summary.json (separate hashed model cohorts; no real fills).
| Scout | forward AUC | flagged calls | hit rate when flagged | base rate | paper P&L of flags after costs |
|---|---|---|---|---|---|
| UpScout | 0.611 | 82 | 46.3% | 13.0% | +73 bp/trade |
| DownScout | 0.647 | 87 | 33.3% | 16.2% | -55 bp/trade |

Skill is real only if forward AUC stays above 0.55 and flagged hit rates stay above the base rate over hundreds of scored calls (history: UpScout AUC 0.61, DownScout 0.57 in 2025–26).

## Latest call (2026-12-25T14:45 UTC)

| coin | P(up move 4h) | P(down move 4h) | P(trend turns up) | P(trend turns down) | flags |
|---|---|---|---|---|---|
| TRXUSDT | 15% | 11% | 24% | 0% |  |
| SOLUSDT | 15% | 15% | 30% | 0% |  |
| FILUSDT | 15% | 14% | 29% | 0% |  |
| TIAUSDT | 14% | 17% | 23% | 0% |  |
| DOTUSDT | 14% | 12% | 28% | 0% |  |
| DOGEUSDT | 13% | 14% | 28% | 0% |  |
| 1000PEPEUSDT | 13% | 16% | 26% | 0% |  |
| ETHUSDT | 13% | 11% | 27% | 0% |  |
| SUIUSDT | 13% | 12% | 29% | 0% |  |
| BCHUSDT | 13% | 14% | 25% | 0% |  |
| BNBUSDT | 13% | 11% | 26% | 0% |  |
| SEIUSDT | 12% | 10% | 27% | 0% |  |
| LTCUSDT | 12% | 13% | 27% | 0% |  |
| XRPUSDT | 12% | 12% | 25% | 0% |  |
| HBARUSDT | 12% | 10% | 28% | 0% |  |
| UNIUSDT | 12% | 10% | 28% | 0% |  |
| AAVEUSDT | 11% | 12% | 27% | 0% |  |
| BTCUSDT | 11% | 11% | 24% | 0% |  |
| INJUSDT | 11% | 11% | 23% | 0% |  |
| NEARUSDT | 11% | 12% | 28% | 0% |  |
| ADAUSDT | 11% | 11% | 28% | 0% |  |
| AVAXUSDT | 11% | 10% | 26% | 0% |  |
| WIFUSDT | 11% | 10% | 24% | 0% |  |
| APTUSDT | 11% | 11% | 26% | 0% |  |
| ETCUSDT | 11% | 11% | 25% | 0% |  |
| LINKUSDT | 11% | 11% | 24% | 0% |  |
| XLMUSDT | 11% | 10% | 26% | 0% |  |
| ATOMUSDT | 10% | 11% | 24% | 0% |  |
| ARBUSDT | 10% | 12% | 25% | 0% |  |
| OPUSDT | 10% | 10% | 23% | 0% |  |
