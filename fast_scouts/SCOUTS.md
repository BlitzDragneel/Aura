# Fast scouts (15-minute candles, 4-hour horizon) — forward record

Updated 2026-12-27 09:19 UTC. Predictions so far: 6371; scored (horizon passed): 6221. Current models trained to 2026-11-03; historical rows may use earlier models. Every prediction is written before its outcome is known. Information only: no bot trades these.


Prospective paper markouts: prospective_fastup_summary.json (separate hashed model cohorts; no real fills).
| Scout | forward AUC | flagged calls | hit rate when flagged | base rate | paper P&L of flags after costs |
|---|---|---|---|---|---|
| UpScout | 0.623 | 82 | 46.3% | 11.1% | +73 bp/trade |
| DownScout | 0.670 | 87 | 33.3% | 15.5% | -55 bp/trade |

Skill is real only if forward AUC stays above 0.55 and flagged hit rates stay above the base rate over hundreds of scored calls (history: UpScout AUC 0.61, DownScout 0.57 in 2025–26).

## Latest call (2026-12-27T09:00 UTC)

| coin | P(up move 4h) | P(down move 4h) | P(trend turns up) | P(trend turns down) | flags |
|---|---|---|---|---|---|
| UNIUSDT | 17% | 21% | 0% | 36% |  |
| ETHUSDT | 12% | 16% | 0% | 31% |  |
| HBARUSDT | 12% | 17% | 0% | 33% |  |
| TRXUSDT | 12% | 11% | 0% | 25% |  |
| AAVEUSDT | 12% | 14% | 0% | 30% |  |
| BNBUSDT | 11% | 14% | 0% | 27% |  |
| BTCUSDT | 11% | 15% | 0% | 30% |  |
| SOLUSDT | 11% | 14% | 0% | 30% |  |
| XRPUSDT | 11% | 15% | 0% | 28% |  |
| INJUSDT | 11% | 15% | 0% | 30% |  |
| LINKUSDT | 11% | 15% | 0% | 31% |  |
| DOGEUSDT | 10% | 17% | 0% | 29% |  |
| XLMUSDT | 10% | 15% | 0% | 31% |  |
| OPUSDT | 10% | 16% | 0% | 31% |  |
| WIFUSDT | 10% | 16% | 0% | 31% |  |
| SUIUSDT | 10% | 14% | 0% | 29% |  |
| BCHUSDT | 10% | 13% | 0% | 28% |  |
| ATOMUSDT | 10% | 17% | 0% | 28% |  |
| ETCUSDT | 10% | 15% | 0% | 29% |  |
| SEIUSDT | 10% | 15% | 0% | 29% |  |
| APTUSDT | 10% | 15% | 0% | 30% |  |
| LTCUSDT | 10% | 14% | 0% | 31% |  |
| FILUSDT | 9% | 16% | 0% | 32% |  |
| ADAUSDT | 9% | 15% | 0% | 29% |  |
| AVAXUSDT | 9% | 14% | 0% | 32% |  |
| TIAUSDT | 9% | 13% | 0% | 29% |  |
| DOTUSDT | 9% | 14% | 0% | 28% |  |
| ARBUSDT | 9% | 16% | 0% | 30% |  |
| 1000PEPEUSDT | 9% | 14% | 0% | 29% |  |
| NEARUSDT | 8% | 13% | 0% | 29% |  |
