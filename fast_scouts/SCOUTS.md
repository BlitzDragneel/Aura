# Fast scouts (15-minute candles, 4-hour horizon) — forward record

Updated 2027-01-01 23:01 UTC. Predictions so far: 10901; scored (horizon passed): 10751. Current models trained to 2026-11-03; historical rows may use earlier models. Every prediction is written before its outcome is known. Information only: no bot trades these.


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

## Latest call (2027-01-01T22:45 UTC)

| coin | says up move 4h | says down move 4h | says trend turns up | says trend turns down | flags |
|---|---|---|---|---|---|
| XRPUSDT | 16% | 16% | 32% | 0% |  |
| LTCUSDT | 16% | 14% | 33% | 0% |  |
| BNBUSDT | 16% | 15% | 32% | 0% |  |
| XLMUSDT | 16% | 15% | 32% | 0% |  |
| HBARUSDT | 15% | 15% | 30% | 0% |  |
| WIFUSDT | 15% | 15% | 32% | 0% |  |
| DOTUSDT | 15% | 14% | 28% | 0% |  |
| LINKUSDT | 14% | 14% | 31% | 0% |  |
| DOGEUSDT | 14% | 19% | 31% | 0% |  |
| ADAUSDT | 14% | 14% | 29% | 0% |  |
| ETCUSDT | 14% | 14% | 28% | 0% |  |
| AVAXUSDT | 14% | 16% | 29% | 0% |  |
| SUIUSDT | 14% | 12% | 31% | 0% |  |
| 1000PEPEUSDT | 13% | 15% | 28% | 0% |  |
| BTCUSDT | 13% | 15% | 29% | 0% |  |
| BCHUSDT | 13% | 13% | 29% | 0% |  |
| SEIUSDT | 13% | 12% | 31% | 0% |  |
| TRXUSDT | 12% | 14% | 30% | 0% |  |
| ETHUSDT | 12% | 13% | 28% | 0% |  |
| FILUSDT | 12% | 13% | 27% | 0% |  |
| SOLUSDT | 12% | 12% | 31% | 0% |  |
| ATOMUSDT | 12% | 12% | 29% | 0% |  |
| AAVEUSDT | 12% | 13% | 28% | 0% |  |
| APTUSDT | 12% | 15% | 29% | 0% |  |
| INJUSDT | 12% | 14% | 26% | 0% |  |
| OPUSDT | 11% | 12% | 27% | 0% |  |
| ARBUSDT | 11% | 15% | 28% | 0% |  |
| TIAUSDT | 11% | 13% | 27% | 0% |  |
| UNIUSDT | 10% | 11% | 24% | 0% |  |
| NEARUSDT | 10% | 12% | 26% | 0% |  |
