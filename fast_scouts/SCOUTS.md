# Fast scouts (15-minute candles, 4-hour horizon) — forward record

Updated 2026-12-29 17:01 UTC. Predictions so far: 8261; scored (horizon passed): 8111. Current models trained to 2026-11-03; historical rows may use earlier models. Every prediction is written before its outcome is known. Information only: no bot trades these.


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

## Latest call (2026-12-29T16:45 UTC)

| coin | says up move 4h | says down move 4h | says trend turns up | says trend turns down | flags |
|---|---|---|---|---|---|
| WIFUSDT | 18% | 16% | 0% | 28% |  |
| NEARUSDT | 18% | 16% | 0% | 30% |  |
| TIAUSDT | 17% | 14% | 28% | 0% |  |
| TRXUSDT | 16% | 12% | 0% | 25% |  |
| DOTUSDT | 15% | 15% | 0% | 27% |  |
| ADAUSDT | 15% | 15% | 29% | 0% |  |
| FILUSDT | 15% | 11% | 34% | 0% |  |
| HBARUSDT | 15% | 13% | 29% | 0% |  |
| INJUSDT | 15% | 12% | 28% | 0% |  |
| XRPUSDT | 14% | 13% | 28% | 0% |  |
| AVAXUSDT | 14% | 14% | 29% | 0% |  |
| BTCUSDT | 14% | 12% | 29% | 0% |  |
| BNBUSDT | 14% | 13% | 29% | 0% |  |
| DOGEUSDT | 13% | 12% | 27% | 0% |  |
| LTCUSDT | 13% | 11% | 0% | 27% |  |
| SEIUSDT | 13% | 10% | 28% | 0% |  |
| ETCUSDT | 13% | 12% | 27% | 0% |  |
| ETHUSDT | 13% | 12% | 28% | 0% |  |
| SOLUSDT | 13% | 12% | 0% | 23% |  |
| ATOMUSDT | 13% | 12% | 29% | 0% |  |
| SUIUSDT | 13% | 11% | 26% | 0% |  |
| OPUSDT | 13% | 11% | 28% | 0% |  |
| 1000PEPEUSDT | 12% | 12% | 27% | 0% |  |
| XLMUSDT | 12% | 12% | 27% | 0% |  |
| APTUSDT | 12% | 12% | 26% | 0% |  |
| UNIUSDT | 12% | 12% | 26% | 0% |  |
| LINKUSDT | 12% | 12% | 27% | 0% |  |
| BCHUSDT | 11% | 12% | 25% | 0% |  |
| ARBUSDT | 11% | 12% | 24% | 0% |  |
| AAVEUSDT | 11% | 9% | 25% | 0% |  |
