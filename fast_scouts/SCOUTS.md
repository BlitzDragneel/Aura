# Fast scouts (15-minute candles, 4-hour horizon) — forward record

Updated 2027-01-01 23:47 UTC. Predictions so far: 10931; scored (horizon passed): 10751. Current models trained to 2026-11-03; historical rows may use earlier models. Every prediction is written before its outcome is known. Information only: no bot trades these.


Prospective paper markouts: prospective_fastup_summary.json (separate hashed model cohorts; no real fills).
| Scout | forward AUC | flagged calls | hit rate when flagged | base rate | paper P&L of flags after costs |
|---|---|---|---|---|---|
| UpScout | 0.568 | 215 | 19.5% | 11.9% | -38 bp/trade |
| DownScout | 0.676 | 123 | 41.5% | 16.5% | -15 bp/trade |

Skill is real only if forward AUC stays above 0.55 and flagged hit rates stay above the base rate over hundreds of scored calls (history: UpScout AUC 0.61, DownScout 0.57 in 2025–26).

## What it said, and what came

| Scout | it said | it came | scored |
|---|---|---|---|
| UpScout | up to 10% | 9.0% | 4264 |
| UpScout | 10% to 20% | 13.5% | 5918 |
| UpScout | 20% to 30% | 18.4% | 499 |
| DownScout | up to 10% | 9.5% | 4330 |
| DownScout | 10% to 20% | 18.7% | 5599 |
| DownScout | 20% to 30% | 39.0% | 792 |

## Latest call (2027-01-01T23:30 UTC)

| coin | says up move 4h | says down move 4h | says trend turns up | says trend turns down | flags |
|---|---|---|---|---|---|
| TRXUSDT | 15% | 13% | 34% | 0% |  |
| BNBUSDT | 14% | 15% | 33% | 0% |  |
| ATOMUSDT | 14% | 12% | 32% | 0% |  |
| ETHUSDT | 14% | 14% | 31% | 0% |  |
| XRPUSDT | 14% | 13% | 32% | 0% |  |
| BTCUSDT | 13% | 14% | 31% | 0% |  |
| AAVEUSDT | 13% | 12% | 28% | 0% |  |
| HBARUSDT | 13% | 14% | 30% | 0% |  |
| ADAUSDT | 13% | 13% | 31% | 0% |  |
| LINKUSDT | 13% | 13% | 30% | 0% |  |
| INJUSDT | 13% | 14% | 31% | 0% |  |
| BCHUSDT | 13% | 12% | 29% | 0% |  |
| DOTUSDT | 13% | 15% | 30% | 0% |  |
| SUIUSDT | 13% | 12% | 29% | 0% |  |
| SOLUSDT | 13% | 11% | 30% | 0% |  |
| WIFUSDT | 13% | 11% | 30% | 0% |  |
| ETCUSDT | 12% | 12% | 30% | 0% |  |
| NEARUSDT | 12% | 13% | 22% | 0% |  |
| XLMUSDT | 12% | 11% | 30% | 0% |  |
| AVAXUSDT | 12% | 13% | 30% | 0% |  |
| LTCUSDT | 11% | 11% | 30% | 0% |  |
| FILUSDT | 11% | 11% | 27% | 0% |  |
| UNIUSDT | 10% | 10% | 26% | 0% |  |
| SEIUSDT | 10% | 11% | 26% | 0% |  |
| 1000PEPEUSDT | 10% | 12% | 29% | 0% |  |
| DOGEUSDT | 10% | 12% | 24% | 0% |  |
| APTUSDT | 9% | 11% | 26% | 0% |  |
| OPUSDT | 9% | 10% | 27% | 0% |  |
| ARBUSDT | 9% | 11% | 25% | 0% |  |
| TIAUSDT | 8% | 11% | 27% | 0% |  |
