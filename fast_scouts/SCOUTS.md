# Fast scouts (15-minute candles, 4-hour horizon) — forward record

Updated 2026-12-26 12:01 UTC. Predictions so far: 5621; scored (horizon passed): 5471. Current models trained to 2026-11-03; historical rows may use earlier models. Every prediction is written before its outcome is known. Information only: no bot trades these.


Prospective paper markouts: prospective_fastup_summary.json (separate hashed model cohorts; no real fills).
| Scout | forward AUC | flagged calls | hit rate when flagged | base rate | paper P&L of flags after costs |
|---|---|---|---|---|---|
| UpScout | 0.621 | 82 | 46.3% | 11.8% | +73 bp/trade |
| DownScout | 0.649 | 87 | 33.3% | 17.2% | -55 bp/trade |

Skill is real only if forward AUC stays above 0.55 and flagged hit rates stay above the base rate over hundreds of scored calls (history: UpScout AUC 0.61, DownScout 0.57 in 2025–26).

## Latest call (2026-12-26T11:45 UTC)

| coin | P(up move 4h) | P(down move 4h) | P(trend turns up) | P(trend turns down) | flags |
|---|---|---|---|---|---|
| TRXUSDT | 16% | 11% | 0% | 20% |  |
| APTUSDT | 13% | 12% | 20% | 0% |  |
| INJUSDT | 13% | 14% | 27% | 0% |  |
| BTCUSDT | 13% | 8% | 0% | 18% |  |
| LTCUSDT | 13% | 9% | 0% | 23% |  |
| AVAXUSDT | 13% | 12% | 21% | 0% |  |
| XRPUSDT | 11% | 7% | 19% | 0% |  |
| HBARUSDT | 11% | 12% | 22% | 0% |  |
| AAVEUSDT | 11% | 8% | 0% | 21% |  |
| BCHUSDT | 10% | 10% | 21% | 0% |  |
| BNBUSDT | 10% | 7% | 0% | 20% |  |
| SUIUSDT | 10% | 11% | 22% | 0% |  |
| DOTUSDT | 10% | 12% | 19% | 0% |  |
| SOLUSDT | 10% | 9% | 0% | 18% |  |
| ETHUSDT | 9% | 7% | 0% | 19% |  |
| LINKUSDT | 9% | 9% | 0% | 19% |  |
| OPUSDT | 9% | 10% | 22% | 0% |  |
| SEIUSDT | 9% | 8% | 0% | 19% |  |
| UNIUSDT | 9% | 7% | 0% | 18% |  |
| WIFUSDT | 9% | 9% | 20% | 0% |  |
| FILUSDT | 9% | 8% | 0% | 21% |  |
| ADAUSDT | 9% | 10% | 20% | 0% |  |
| NEARUSDT | 8% | 7% | 22% | 0% |  |
| ARBUSDT | 8% | 7% | 0% | 22% |  |
| TIAUSDT | 8% | 7% | 0% | 20% |  |
| ETCUSDT | 8% | 8% | 0% | 19% |  |
| 1000PEPEUSDT | 8% | 8% | 21% | 0% |  |
| ATOMUSDT | 8% | 8% | 18% | 0% |  |
| XLMUSDT | 7% | 8% | 0% | 20% |  |
| DOGEUSDT | 7% | 8% | 19% | 0% |  |
