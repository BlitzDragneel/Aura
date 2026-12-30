# Fast scouts (15-minute candles, 4-hour horizon) — forward record

Updated 2026-12-30 17:01 UTC. Predictions so far: 9101; scored (horizon passed): 8951. Current models trained to 2026-11-03; historical rows may use earlier models. Every prediction is written before its outcome is known. Information only: no bot trades these.


Prospective paper markouts: prospective_fastup_summary.json (separate hashed model cohorts; no real fills).
| Scout | forward AUC | flagged calls | hit rate when flagged | base rate | paper P&L of flags after costs |
|---|---|---|---|---|---|
| UpScout | 0.559 | 210 | 20.0% | 11.2% | -38 bp/trade |
| DownScout | 0.660 | 121 | 41.3% | 15.8% | -18 bp/trade |

Skill is real only if forward AUC stays above 0.55 and flagged hit rates stay above the base rate over hundreds of scored calls (history: UpScout AUC 0.61, DownScout 0.57 in 2025–26).

## What it said, and what came

| Scout | it said | it came | scored |
|---|---|---|---|
| UpScout | up to 10% | 8.8% | 3589 |
| UpScout | 10% to 20% | 12.2% | 4845 |
| UpScout | 20% to 30% | 19.0% | 448 |
| DownScout | up to 10% | 9.9% | 3430 |
| DownScout | 10% to 20% | 16.7% | 4760 |
| DownScout | 20% to 30% | 38.3% | 731 |

## Latest call (2026-12-30T16:45 UTC)

| coin | says up move 4h | says down move 4h | says trend turns up | says trend turns down | flags |
|---|---|---|---|---|---|
| TRXUSDT | 20% | 15% | 0% | 29% |  |
| XRPUSDT | 18% | 13% | 33% | 0% |  |
| XLMUSDT | 18% | 14% | 32% | 0% |  |
| APTUSDT | 17% | 15% | 31% | 0% |  |
| LTCUSDT | 16% | 12% | 31% | 0% |  |
| BTCUSDT | 16% | 12% | 0% | 23% |  |
| ETHUSDT | 16% | 13% | 32% | 0% |  |
| ARBUSDT | 16% | 13% | 31% | 0% |  |
| 1000PEPEUSDT | 16% | 13% | 30% | 0% |  |
| DOGEUSDT | 16% | 12% | 31% | 0% |  |
| BNBUSDT | 16% | 12% | 31% | 0% |  |
| AVAXUSDT | 15% | 11% | 30% | 0% |  |
| SUIUSDT | 15% | 13% | 30% | 0% |  |
| ATOMUSDT | 15% | 14% | 0% | 34% |  |
| FILUSDT | 15% | 10% | 31% | 0% |  |
| SEIUSDT | 15% | 11% | 30% | 0% |  |
| HBARUSDT | 15% | 12% | 29% | 0% |  |
| LINKUSDT | 15% | 12% | 29% | 0% |  |
| ETCUSDT | 15% | 12% | 30% | 0% |  |
| BCHUSDT | 14% | 11% | 29% | 0% |  |
| ADAUSDT | 14% | 12% | 29% | 0% |  |
| SOLUSDT | 14% | 11% | 29% | 0% |  |
| AAVEUSDT | 14% | 12% | 0% | 25% |  |
| DOTUSDT | 13% | 9% | 29% | 0% |  |
| UNIUSDT | 13% | 12% | 0% | 27% |  |
| OPUSDT | 13% | 11% | 0% | 27% |  |
| NEARUSDT | 13% | 13% | 27% | 0% |  |
| TIAUSDT | 12% | 10% | 31% | 0% |  |
| INJUSDT | 12% | 9% | 25% | 0% |  |
| WIFUSDT | 10% | 10% | 27% | 0% |  |
