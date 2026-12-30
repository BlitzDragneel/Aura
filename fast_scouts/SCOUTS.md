# Fast scouts (15-minute candles, 4-hour horizon) — forward record

Updated 2026-12-30 19:01 UTC. Predictions so far: 9191; scored (horizon passed): 9011. Current models trained to 2026-11-03; historical rows may use earlier models. Every prediction is written before its outcome is known. Information only: no bot trades these.


Prospective paper markouts: prospective_fastup_summary.json (separate hashed model cohorts; no real fills).
| Scout | forward AUC | flagged calls | hit rate when flagged | base rate | paper P&L of flags after costs |
|---|---|---|---|---|---|
| UpScout | 0.555 | 210 | 20.0% | 11.1% | -38 bp/trade |
| DownScout | 0.666 | 121 | 41.3% | 16.3% | -18 bp/trade |

Skill is real only if forward AUC stays above 0.55 and flagged hit rates stay above the base rate over hundreds of scored calls (history: UpScout AUC 0.61, DownScout 0.57 in 2025–26).

## What it said, and what came

| Scout | it said | it came | scored |
|---|---|---|---|
| UpScout | up to 10% | 8.8% | 3589 |
| UpScout | 10% to 20% | 12.1% | 4892 |
| UpScout | 20% to 30% | 18.4% | 461 |
| DownScout | up to 10% | 9.9% | 3430 |
| DownScout | 10% to 20% | 17.4% | 4809 |
| DownScout | 20% to 30% | 38.7% | 742 |

## Latest call (2026-12-30T18:45 UTC)

| coin | says up move 4h | says down move 4h | says trend turns up | says trend turns down | flags |
|---|---|---|---|---|---|
| SUIUSDT | 18% | 15% | 34% | 0% |  |
| ARBUSDT | 16% | 13% | 32% | 0% |  |
| XLMUSDT | 16% | 14% | 33% | 0% |  |
| XRPUSDT | 16% | 13% | 34% | 0% |  |
| ATOMUSDT | 15% | 14% | 31% | 0% |  |
| APTUSDT | 15% | 12% | 32% | 0% |  |
| INJUSDT | 15% | 10% | 30% | 0% |  |
| LINKUSDT | 15% | 12% | 31% | 0% |  |
| SEIUSDT | 14% | 11% | 32% | 0% |  |
| DOTUSDT | 14% | 11% | 31% | 0% |  |
| AVAXUSDT | 14% | 12% | 31% | 0% |  |
| TRXUSDT | 14% | 11% | 31% | 0% |  |
| SOLUSDT | 14% | 12% | 30% | 0% |  |
| ADAUSDT | 14% | 11% | 30% | 0% |  |
| HBARUSDT | 14% | 11% | 29% | 0% |  |
| OPUSDT | 13% | 11% | 32% | 0% |  |
| TIAUSDT | 13% | 10% | 32% | 0% |  |
| AAVEUSDT | 13% | 11% | 30% | 0% |  |
| DOGEUSDT | 13% | 11% | 30% | 0% |  |
| ETCUSDT | 13% | 11% | 31% | 0% |  |
| ETHUSDT | 13% | 11% | 29% | 0% |  |
| BCHUSDT | 13% | 11% | 29% | 0% |  |
| BNBUSDT | 12% | 11% | 29% | 0% |  |
| 1000PEPEUSDT | 12% | 11% | 28% | 0% |  |
| BTCUSDT | 12% | 11% | 28% | 0% |  |
| NEARUSDT | 11% | 11% | 27% | 0% |  |
| UNIUSDT | 11% | 11% | 28% | 0% |  |
| LTCUSDT | 11% | 10% | 27% | 0% |  |
| FILUSDT | 10% | 8% | 27% | 0% |  |
| WIFUSDT | 8% | 8% | 24% | 0% |  |
