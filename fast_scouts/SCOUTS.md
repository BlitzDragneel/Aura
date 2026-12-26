# Fast scouts (15-minute candles, 4-hour horizon) — forward record

Updated 2026-12-26 11:01 UTC. Predictions so far: 5591; scored (horizon passed): 5441. Current models trained to 2026-11-03; historical rows may use earlier models. Every prediction is written before its outcome is known. Information only: no bot trades these.


Prospective paper markouts: prospective_fastup_summary.json (separate hashed model cohorts; no real fills).
| Scout | forward AUC | flagged calls | hit rate when flagged | base rate | paper P&L of flags after costs |
|---|---|---|---|---|---|
| UpScout | 0.620 | 82 | 46.3% | 11.8% | +73 bp/trade |
| DownScout | 0.647 | 87 | 33.3% | 17.3% | -55 bp/trade |

Skill is real only if forward AUC stays above 0.55 and flagged hit rates stay above the base rate over hundreds of scored calls (history: UpScout AUC 0.61, DownScout 0.57 in 2025–26).

## Latest call (2026-12-26T10:45 UTC)

| coin | P(up move 4h) | P(down move 4h) | P(trend turns up) | P(trend turns down) | flags |
|---|---|---|---|---|---|
| BTCUSDT | 13% | 9% | 26% | 0% |  |
| TRXUSDT | 13% | 9% | 0% | 22% |  |
| BNBUSDT | 11% | 10% | 0% | 24% |  |
| ETHUSDT | 11% | 10% | 0% | 26% |  |
| APTUSDT | 11% | 14% | 22% | 0% |  |
| LINKUSDT | 11% | 11% | 23% | 0% |  |
| AVAXUSDT | 11% | 13% | 21% | 0% |  |
| BCHUSDT | 10% | 11% | 0% | 24% |  |
| XRPUSDT | 10% | 8% | 19% | 0% |  |
| HBARUSDT | 10% | 12% | 22% | 0% |  |
| INJUSDT | 10% | 12% | 23% | 0% |  |
| UNIUSDT | 10% | 9% | 0% | 25% |  |
| SUIUSDT | 10% | 12% | 24% | 0% |  |
| WIFUSDT | 10% | 11% | 22% | 0% |  |
| NEARUSDT | 10% | 11% | 23% | 0% |  |
| AAVEUSDT | 10% | 9% | 0% | 23% |  |
| ADAUSDT | 9% | 11% | 22% | 0% |  |
| LTCUSDT | 9% | 10% | 0% | 26% |  |
| FILUSDT | 9% | 9% | 0% | 25% |  |
| SEIUSDT | 9% | 8% | 22% | 0% |  |
| SOLUSDT | 9% | 9% | 0% | 24% |  |
| OPUSDT | 9% | 9% | 20% | 0% |  |
| ATOMUSDT | 9% | 9% | 23% | 0% |  |
| TIAUSDT | 9% | 8% | 20% | 0% |  |
| ETCUSDT | 8% | 9% | 0% | 26% |  |
| ARBUSDT | 8% | 8% | 22% | 0% |  |
| DOTUSDT | 8% | 12% | 19% | 0% |  |
| DOGEUSDT | 8% | 8% | 21% | 0% |  |
| XLMUSDT | 7% | 8% | 19% | 0% |  |
| 1000PEPEUSDT | 7% | 7% | 22% | 0% |  |
