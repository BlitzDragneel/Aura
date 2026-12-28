# Fast scouts (15-minute candles, 4-hour horizon) — forward record

Updated 2026-12-28 05:01 UTC. Predictions so far: 7061; scored (horizon passed): 6911. Current models trained to 2026-11-03; historical rows may use earlier models. Every prediction is written before its outcome is known. Information only: no bot trades these.


Prospective paper markouts: prospective_fastup_summary.json (separate hashed model cohorts; no real fills).
| Scout | forward AUC | flagged calls | hit rate when flagged | base rate | paper P&L of flags after costs |
|---|---|---|---|---|---|
| UpScout | 0.592 | 186 | 20.4% | 10.6% | -45 bp/trade |
| DownScout | 0.699 | 113 | 44.2% | 17.1% | -15 bp/trade |

Skill is real only if forward AUC stays above 0.55 and flagged hit rates stay above the base rate over hundreds of scored calls (history: UpScout AUC 0.61, DownScout 0.57 in 2025–26).

## What it said, and what came

| Scout | it said | it came | scored |
|---|---|---|---|
| UpScout | up to 10% | 8.0% | 3306 |
| UpScout | 10% to 20% | 12.3% | 3197 |
| UpScout | 20% to 30% | 20.9% | 339 |
| DownScout | up to 10% | 9.7% | 3207 |
| DownScout | 10% to 20% | 19.7% | 3063 |
| DownScout | 20% to 30% | 43.8% | 612 |

## Latest call (2026-12-28T04:45 UTC)

| coin | says up move 4h | says down move 4h | says trend turns up | says trend turns down | flags |
|---|---|---|---|---|---|
| TRXUSDT | 24% | 13% | 36% | 0% |  |
| 1000PEPEUSDT | 17% | 12% | 27% | 0% |  |
| AAVEUSDT | 17% | 10% | 27% | 0% |  |
| ATOMUSDT | 17% | 14% | 32% | 0% |  |
| BCHUSDT | 16% | 15% | 30% | 0% |  |
| SEIUSDT | 16% | 14% | 31% | 0% |  |
| NEARUSDT | 16% | 12% | 28% | 0% |  |
| XLMUSDT | 15% | 11% | 32% | 0% |  |
| OPUSDT | 15% | 12% | 30% | 0% |  |
| ARBUSDT | 15% | 10% | 32% | 0% |  |
| DOTUSDT | 14% | 11% | 29% | 0% |  |
| ETCUSDT | 14% | 12% | 29% | 0% |  |
| DOGEUSDT | 14% | 12% | 30% | 0% |  |
| LTCUSDT | 14% | 11% | 29% | 0% |  |
| TIAUSDT | 14% | 12% | 29% | 0% |  |
| SUIUSDT | 14% | 12% | 28% | 0% |  |
| AVAXUSDT | 14% | 11% | 30% | 0% |  |
| FILUSDT | 14% | 11% | 27% | 0% |  |
| WIFUSDT | 14% | 11% | 27% | 0% |  |
| ADAUSDT | 13% | 12% | 26% | 0% |  |
| SOLUSDT | 13% | 12% | 29% | 0% |  |
| BNBUSDT | 13% | 12% | 30% | 0% |  |
| UNIUSDT | 12% | 10% | 24% | 0% |  |
| XRPUSDT | 12% | 11% | 30% | 0% |  |
| LINKUSDT | 12% | 12% | 28% | 0% |  |
| BTCUSDT | 12% | 11% | 29% | 0% |  |
| APTUSDT | 11% | 11% | 28% | 0% |  |
| HBARUSDT | 11% | 11% | 25% | 0% |  |
| ETHUSDT | 11% | 11% | 27% | 0% |  |
| INJUSDT | 11% | 10% | 26% | 0% |  |
