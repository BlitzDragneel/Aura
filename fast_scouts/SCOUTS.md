# Fast scouts (15-minute candles, 4-hour horizon) — forward record

Updated 2026-12-27 09:01 UTC. Predictions so far: 6341; scored (horizon passed): 6221. Current models trained to 2026-11-03; historical rows may use earlier models. Every prediction is written before its outcome is known. Information only: no bot trades these.


Prospective paper markouts: prospective_fastup_summary.json (separate hashed model cohorts; no real fills).
| Scout | forward AUC | flagged calls | hit rate when flagged | base rate | paper P&L of flags after costs |
|---|---|---|---|---|---|
| UpScout | 0.623 | 82 | 46.3% | 11.1% | +73 bp/trade |
| DownScout | 0.670 | 87 | 33.3% | 15.5% | -55 bp/trade |

Skill is real only if forward AUC stays above 0.55 and flagged hit rates stay above the base rate over hundreds of scored calls (history: UpScout AUC 0.61, DownScout 0.57 in 2025–26).

## Latest call (2026-12-27T08:45 UTC)

| coin | P(up move 4h) | P(down move 4h) | P(trend turns up) | P(trend turns down) | flags |
|---|---|---|---|---|---|
| UNIUSDT | 16% | 19% | 0% | 35% |  |
| ETHUSDT | 15% | 15% | 0% | 33% |  |
| LINKUSDT | 11% | 13% | 0% | 32% |  |
| BNBUSDT | 11% | 11% | 0% | 26% |  |
| AAVEUSDT | 11% | 11% | 0% | 30% |  |
| SOLUSDT | 11% | 11% | 0% | 29% |  |
| INJUSDT | 11% | 11% | 0% | 30% |  |
| WIFUSDT | 11% | 11% | 0% | 30% |  |
| BTCUSDT | 11% | 12% | 0% | 29% |  |
| OPUSDT | 11% | 14% | 0% | 32% |  |
| XRPUSDT | 11% | 12% | 0% | 28% |  |
| SEIUSDT | 10% | 11% | 0% | 26% |  |
| HBARUSDT | 10% | 11% | 0% | 29% |  |
| TIAUSDT | 10% | 11% | 0% | 30% |  |
| BCHUSDT | 10% | 10% | 0% | 26% |  |
| ETCUSDT | 10% | 10% | 0% | 29% |  |
| APTUSDT | 10% | 10% | 0% | 29% |  |
| SUIUSDT | 10% | 9% | 0% | 29% |  |
| FILUSDT | 10% | 11% | 0% | 30% |  |
| DOGEUSDT | 10% | 11% | 0% | 27% |  |
| ATOMUSDT | 10% | 11% | 0% | 27% |  |
| ARBUSDT | 10% | 12% | 0% | 29% |  |
| XLMUSDT | 10% | 10% | 0% | 29% |  |
| TRXUSDT | 9% | 8% | 0% | 20% |  |
| LTCUSDT | 9% | 10% | 0% | 27% |  |
| DOTUSDT | 9% | 9% | 0% | 30% |  |
| ADAUSDT | 9% | 9% | 0% | 28% |  |
| NEARUSDT | 9% | 9% | 0% | 26% |  |
| AVAXUSDT | 8% | 9% | 0% | 29% |  |
| 1000PEPEUSDT | 8% | 10% | 0% | 28% |  |
