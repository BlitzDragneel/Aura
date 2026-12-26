# Fast scouts (15-minute candles, 4-hour horizon) — forward record

Updated 2026-12-26 01:01 UTC. Predictions so far: 5231; scored (horizon passed): 5081. Current models trained to 2026-11-03; historical rows may use earlier models. Every prediction is written before its outcome is known. Information only: no bot trades these.


Prospective paper markouts: prospective_fastup_summary.json (separate hashed model cohorts; no real fills).
| Scout | forward AUC | flagged calls | hit rate when flagged | base rate | paper P&L of flags after costs |
|---|---|---|---|---|---|
| UpScout | 0.607 | 82 | 46.3% | 12.5% | +73 bp/trade |
| DownScout | 0.672 | 87 | 33.3% | 16.5% | -55 bp/trade |

Skill is real only if forward AUC stays above 0.55 and flagged hit rates stay above the base rate over hundreds of scored calls (history: UpScout AUC 0.61, DownScout 0.57 in 2025–26).

## Latest call (2026-12-26T00:45 UTC)

| coin | P(up move 4h) | P(down move 4h) | P(trend turns up) | P(trend turns down) | flags |
|---|---|---|---|---|---|
| TIAUSDT | 14% | 13% | 0% | 31% |  |
| BCHUSDT | 12% | 14% | 0% | 28% |  |
| INJUSDT | 12% | 10% | 0% | 29% |  |
| TRXUSDT | 11% | 7% | 23% | 0% |  |
| UNIUSDT | 11% | 10% | 0% | 29% |  |
| LINKUSDT | 11% | 11% | 0% | 27% |  |
| OPUSDT | 11% | 11% | 0% | 30% |  |
| DOTUSDT | 11% | 11% | 0% | 27% |  |
| XLMUSDT | 11% | 11% | 0% | 28% |  |
| FILUSDT | 10% | 10% | 0% | 26% |  |
| ETHUSDT | 10% | 10% | 0% | 25% |  |
| ETCUSDT | 10% | 10% | 0% | 25% |  |
| 1000PEPEUSDT | 10% | 8% | 0% | 25% |  |
| BTCUSDT | 10% | 11% | 0% | 28% |  |
| AVAXUSDT | 10% | 11% | 0% | 25% |  |
| ATOMUSDT | 10% | 9% | 0% | 25% |  |
| WIFUSDT | 10% | 11% | 0% | 27% |  |
| LTCUSDT | 10% | 7% | 0% | 21% |  |
| ARBUSDT | 10% | 9% | 0% | 28% |  |
| NEARUSDT | 10% | 9% | 0% | 26% |  |
| SEIUSDT | 10% | 10% | 0% | 27% |  |
| BNBUSDT | 10% | 10% | 0% | 24% |  |
| SUIUSDT | 9% | 10% | 0% | 25% |  |
| HBARUSDT | 9% | 11% | 0% | 27% |  |
| DOGEUSDT | 9% | 10% | 0% | 26% |  |
| ADAUSDT | 9% | 10% | 0% | 25% |  |
| SOLUSDT | 9% | 10% | 0% | 22% |  |
| APTUSDT | 9% | 10% | 0% | 26% |  |
| AAVEUSDT | 9% | 9% | 0% | 24% |  |
| XRPUSDT | 9% | 9% | 0% | 23% |  |
