# Fast scouts (15-minute candles, 4-hour horizon) — forward record

Updated 2026-12-29 17:51 UTC. Predictions so far: 8291; scored (horizon passed): 8111. Current models trained to 2026-11-03; historical rows may use earlier models. Every prediction is written before its outcome is known. Information only: no bot trades these.


Prospective paper markouts: prospective_fastup_summary.json (separate hashed model cohorts; no real fills).
| Scout | forward AUC | flagged calls | hit rate when flagged | base rate | paper P&L of flags after costs |
|---|---|---|---|---|---|
| UpScout | 0.572 | 208 | 19.7% | 10.7% | -38 bp/trade |
| DownScout | 0.666 | 117 | 42.7% | 16.9% | -15 bp/trade |

Skill is real only if forward AUC stays above 0.55 and flagged hit rates stay above the base rate over hundreds of scored calls (history: UpScout AUC 0.61, DownScout 0.57 in 2025–26).

## What it said, and what came

| Scout | it said | it came | scored |
|---|---|---|---|
| UpScout | up to 10% | 8.0% | 3430 |
| UpScout | 10% to 20% | 11.9% | 4180 |
| UpScout | 20% to 30% | 19.0% | 432 |
| DownScout | up to 10% | 10.3% | 3285 |
| DownScout | 10% to 20% | 18.3% | 4118 |
| DownScout | 20% to 30% | 40.4% | 678 |

## Latest call (2026-12-29T17:30 UTC)

| coin | says up move 4h | says down move 4h | says trend turns up | says trend turns down | flags |
|---|---|---|---|---|---|
| WIFUSDT | 18% | 16% | 0% | 28% |  |
| SOLUSDT | 17% | 13% | 32% | 0% |  |
| XRPUSDT | 17% | 12% | 34% | 0% |  |
| NEARUSDT | 17% | 13% | 0% | 28% |  |
| ADAUSDT | 17% | 14% | 31% | 0% |  |
| TRXUSDT | 16% | 10% | 0% | 23% |  |
| TIAUSDT | 16% | 13% | 0% | 25% |  |
| FILUSDT | 16% | 12% | 35% | 0% |  |
| INJUSDT | 16% | 13% | 30% | 0% |  |
| LTCUSDT | 16% | 15% | 0% | 26% |  |
| ATOMUSDT | 15% | 14% | 33% | 0% |  |
| OPUSDT | 14% | 11% | 31% | 0% |  |
| ETHUSDT | 14% | 11% | 31% | 0% |  |
| DOTUSDT | 14% | 12% | 0% | 24% |  |
| ETCUSDT | 14% | 12% | 30% | 0% |  |
| HBARUSDT | 14% | 11% | 29% | 0% |  |
| DOGEUSDT | 14% | 12% | 29% | 0% |  |
| SEIUSDT | 13% | 10% | 30% | 0% |  |
| SUIUSDT | 13% | 11% | 29% | 0% |  |
| BTCUSDT | 13% | 11% | 31% | 0% |  |
| AAVEUSDT | 13% | 10% | 28% | 0% |  |
| AVAXUSDT | 13% | 11% | 30% | 0% |  |
| 1000PEPEUSDT | 13% | 11% | 30% | 0% |  |
| ARBUSDT | 12% | 11% | 28% | 0% |  |
| BNBUSDT | 12% | 11% | 30% | 0% |  |
| BCHUSDT | 12% | 10% | 29% | 0% |  |
| LINKUSDT | 12% | 11% | 28% | 0% |  |
| UNIUSDT | 12% | 10% | 28% | 0% |  |
| XLMUSDT | 12% | 11% | 0% | 22% |  |
| APTUSDT | 11% | 11% | 27% | 0% |  |
