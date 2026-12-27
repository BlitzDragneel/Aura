# Fast scouts (15-minute candles, 4-hour horizon) — forward record

Updated 2026-12-27 10:01 UTC. Predictions so far: 6401; scored (horizon passed): 6251. Current models trained to 2026-11-03; historical rows may use earlier models. Every prediction is written before its outcome is known. Information only: no bot trades these.


Prospective paper markouts: prospective_fastup_summary.json (separate hashed model cohorts; no real fills).
| Scout | forward AUC | flagged calls | hit rate when flagged | base rate | paper P&L of flags after costs |
|---|---|---|---|---|---|
| UpScout | 0.616 | 82 | 46.3% | 11.2% | +73 bp/trade |
| DownScout | 0.671 | 87 | 33.3% | 15.5% | -55 bp/trade |

Skill is real only if forward AUC stays above 0.55 and flagged hit rates stay above the base rate over hundreds of scored calls (history: UpScout AUC 0.61, DownScout 0.57 in 2025–26).

## Latest call (2026-12-27T09:45 UTC)

| coin | P(up move 4h) | P(down move 4h) | P(trend turns up) | P(trend turns down) | flags |
|---|---|---|---|---|---|
| TRXUSDT | 16% | 16% | 0% | 31% |  |
| UNIUSDT | 15% | 18% | 0% | 35% |  |
| ETHUSDT | 14% | 15% | 0% | 30% |  |
| HBARUSDT | 13% | 16% | 0% | 30% |  |
| LTCUSDT | 12% | 16% | 0% | 32% |  |
| BTCUSDT | 12% | 15% | 0% | 30% |  |
| BNBUSDT | 12% | 15% | 0% | 30% |  |
| AAVEUSDT | 12% | 15% | 0% | 30% |  |
| DOGEUSDT | 12% | 15% | 0% | 29% |  |
| OPUSDT | 12% | 15% | 0% | 32% |  |
| LINKUSDT | 12% | 14% | 0% | 31% |  |
| WIFUSDT | 12% | 15% | 0% | 30% |  |
| SUIUSDT | 11% | 14% | 0% | 30% |  |
| SOLUSDT | 11% | 14% | 0% | 30% |  |
| BCHUSDT | 11% | 14% | 0% | 28% |  |
| INJUSDT | 11% | 15% | 0% | 30% |  |
| AVAXUSDT | 11% | 15% | 0% | 30% |  |
| XRPUSDT | 11% | 15% | 0% | 28% |  |
| ADAUSDT | 11% | 15% | 0% | 30% |  |
| FILUSDT | 11% | 14% | 0% | 30% |  |
| ATOMUSDT | 11% | 14% | 0% | 29% |  |
| APTUSDT | 11% | 15% | 0% | 30% |  |
| XLMUSDT | 11% | 14% | 0% | 32% |  |
| ETCUSDT | 11% | 15% | 0% | 29% |  |
| TIAUSDT | 11% | 14% | 0% | 29% |  |
| SEIUSDT | 11% | 14% | 0% | 29% |  |
| DOTUSDT | 10% | 13% | 0% | 29% |  |
| NEARUSDT | 10% | 13% | 0% | 27% |  |
| 1000PEPEUSDT | 10% | 12% | 0% | 28% |  |
| ARBUSDT | 10% | 13% | 0% | 28% |  |
