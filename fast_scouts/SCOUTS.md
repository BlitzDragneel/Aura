# Fast scouts (15-minute candles, 4-hour horizon) — forward record

Updated 2026-12-28 18:52 UTC. Predictions so far: 7511; scored (horizon passed): 7301. Current models trained to 2026-11-03; historical rows may use earlier models. Every prediction is written before its outcome is known. Information only: no bot trades these.


Prospective paper markouts: prospective_fastup_summary.json (separate hashed model cohorts; no real fills).
| Scout | forward AUC | flagged calls | hit rate when flagged | base rate | paper P&L of flags after costs |
|---|---|---|---|---|---|
| UpScout | 0.575 | 206 | 19.9% | 10.2% | -39 bp/trade |
| DownScout | 0.691 | 116 | 43.1% | 17.6% | -15 bp/trade |

Skill is real only if forward AUC stays above 0.55 and flagged hit rates stay above the base rate over hundreds of scored calls (history: UpScout AUC 0.61, DownScout 0.57 in 2025–26).

## What it said, and what came

| Scout | it said | it came | scored |
|---|---|---|---|
| UpScout | up to 10% | 8.0% | 3306 |
| UpScout | 10% to 20% | 11.2% | 3512 |
| UpScout | 20% to 30% | 18.8% | 414 |
| DownScout | up to 10% | 9.7% | 3208 |
| DownScout | 10% to 20% | 20.5% | 3412 |
| DownScout | 20% to 30% | 42.1% | 651 |

## Latest call (2026-12-28T18:30 UTC)

| coin | says up move 4h | says down move 4h | says trend turns up | says trend turns down | flags |
|---|---|---|---|---|---|
| TRXUSDT | 21% | 17% | 0% | 28% |  |
| LINKUSDT | 17% | 17% | 32% | 0% |  |
| WIFUSDT | 16% | 14% | 33% | 0% |  |
| LTCUSDT | 15% | 16% | 33% | 0% |  |
| XLMUSDT | 14% | 15% | 26% | 0% |  |
| ATOMUSDT | 14% | 14% | 31% | 0% |  |
| SEIUSDT | 13% | 16% | 28% | 0% |  |
| BNBUSDT | 13% | 13% | 0% | 24% |  |
| HBARUSDT | 13% | 15% | 30% | 0% |  |
| INJUSDT | 13% | 14% | 33% | 0% |  |
| AVAXUSDT | 13% | 14% | 32% | 0% |  |
| DOTUSDT | 12% | 13% | 29% | 0% |  |
| BCHUSDT | 12% | 13% | 28% | 0% |  |
| ARBUSDT | 12% | 14% | 27% | 0% |  |
| BTCUSDT | 12% | 13% | 26% | 0% |  |
| ETHUSDT | 12% | 13% | 0% | 24% |  |
| TIAUSDT | 12% | 13% | 31% | 0% |  |
| AAVEUSDT | 12% | 13% | 0% | 24% |  |
| ADAUSDT | 11% | 13% | 25% | 0% |  |
| APTUSDT | 11% | 14% | 29% | 0% |  |
| FILUSDT | 11% | 14% | 27% | 0% |  |
| DOGEUSDT | 11% | 13% | 0% | 24% |  |
| SOLUSDT | 11% | 13% | 0% | 25% |  |
| 1000PEPEUSDT | 11% | 14% | 29% | 0% |  |
| SUIUSDT | 11% | 14% | 27% | 0% |  |
| ETCUSDT | 11% | 14% | 27% | 0% |  |
| NEARUSDT | 10% | 13% | 28% | 0% |  |
| XRPUSDT | 10% | 14% | 26% | 0% |  |
| OPUSDT | 10% | 14% | 26% | 0% |  |
| UNIUSDT | 9% | 11% | 27% | 0% |  |
