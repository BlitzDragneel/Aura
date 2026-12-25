# Fast scouts (15-minute candles, 4-hour horizon) — forward record

Updated 2026-12-25 08:01 UTC. Predictions so far: 4631; scored (horizon passed): 4511. Current models trained to 2026-11-03; historical rows may use earlier models. Every prediction is written before its outcome is known. Information only: no bot trades these.


Prospective paper markouts: prospective_fastup_summary.json (separate hashed model cohorts; no real fills).
| Scout | forward AUC | flagged calls | hit rate when flagged | base rate | paper P&L of flags after costs |
|---|---|---|---|---|---|
| UpScout | 0.635 | 82 | 46.3% | 12.8% | +73 bp/trade |
| DownScout | 0.635 | 87 | 33.3% | 16.4% | -55 bp/trade |

Skill is real only if forward AUC stays above 0.55 and flagged hit rates stay above the base rate over hundreds of scored calls (history: UpScout AUC 0.61, DownScout 0.57 in 2025–26).

## Latest call (2026-12-25T07:45 UTC)

| coin | P(up move 4h) | P(down move 4h) | P(trend turns up) | P(trend turns down) | flags |
|---|---|---|---|---|---|
| BTCUSDT | 17% | 16% | 0% | 31% |  |
| SOLUSDT | 16% | 13% | 0% | 29% |  |
| XLMUSDT | 16% | 12% | 0% | 30% |  |
| BCHUSDT | 16% | 13% | 0% | 31% |  |
| 1000PEPEUSDT | 16% | 12% | 0% | 30% |  |
| SUIUSDT | 16% | 11% | 0% | 32% |  |
| BNBUSDT | 15% | 13% | 0% | 29% |  |
| TRXUSDT | 15% | 10% | 29% | 0% |  |
| AAVEUSDT | 15% | 13% | 0% | 31% |  |
| ETHUSDT | 15% | 13% | 0% | 30% |  |
| AVAXUSDT | 15% | 13% | 0% | 31% |  |
| DOTUSDT | 15% | 12% | 0% | 32% |  |
| SEIUSDT | 15% | 12% | 0% | 31% |  |
| XRPUSDT | 14% | 11% | 0% | 28% |  |
| OPUSDT | 14% | 13% | 0% | 32% |  |
| FILUSDT | 14% | 12% | 0% | 29% |  |
| DOGEUSDT | 14% | 12% | 0% | 29% |  |
| WIFUSDT | 14% | 14% | 0% | 33% |  |
| ATOMUSDT | 14% | 11% | 0% | 27% |  |
| ADAUSDT | 14% | 12% | 0% | 29% |  |
| ETCUSDT | 14% | 13% | 0% | 30% |  |
| UNIUSDT | 14% | 10% | 23% | 0% |  |
| HBARUSDT | 13% | 11% | 0% | 28% |  |
| APTUSDT | 13% | 11% | 0% | 28% |  |
| LINKUSDT | 13% | 11% | 0% | 28% |  |
| TIAUSDT | 13% | 12% | 0% | 29% |  |
| NEARUSDT | 13% | 10% | 26% | 0% |  |
| LTCUSDT | 13% | 9% | 0% | 25% |  |
| INJUSDT | 10% | 10% | 0% | 28% |  |
| ARBUSDT | 9% | 9% | 0% | 27% |  |
