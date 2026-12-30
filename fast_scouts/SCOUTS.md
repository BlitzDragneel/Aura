# Fast scouts (15-minute candles, 4-hour horizon) — forward record

Updated 2026-12-30 03:04 UTC. Predictions so far: 8621; scored (horizon passed): 8441. Current models trained to 2026-11-03; historical rows may use earlier models. Every prediction is written before its outcome is known. Information only: no bot trades these.


Prospective paper markouts: prospective_fastup_summary.json (separate hashed model cohorts; no real fills).
| Scout | forward AUC | flagged calls | hit rate when flagged | base rate | paper P&L of flags after costs |
|---|---|---|---|---|---|
| UpScout | 0.570 | 209 | 19.6% | 10.4% | -39 bp/trade |
| DownScout | 0.663 | 117 | 42.7% | 16.6% | -15 bp/trade |

Skill is real only if forward AUC stays above 0.55 and flagged hit rates stay above the base rate over hundreds of scored calls (history: UpScout AUC 0.61, DownScout 0.57 in 2025–26).

## What it said, and what came

| Scout | it said | it came | scored |
|---|---|---|---|
| UpScout | up to 10% | 8.0% | 3480 |
| UpScout | 10% to 20% | 11.4% | 4454 |
| UpScout | 20% to 30% | 19.2% | 438 |
| DownScout | up to 10% | 10.2% | 3338 |
| DownScout | 10% to 20% | 17.8% | 4381 |
| DownScout | 20% to 30% | 39.9% | 692 |

## Latest call (2026-12-30T02:45 UTC)

| coin | says up move 4h | says down move 4h | says trend turns up | says trend turns down | flags |
|---|---|---|---|---|---|
| TRXUSDT | 17% | 12% | 30% | 0% |  |
| WIFUSDT | 14% | 13% | 30% | 0% |  |
| NEARUSDT | 14% | 14% | 0% | 27% |  |
| BTCUSDT | 12% | 13% | 0% | 27% |  |
| AAVEUSDT | 12% | 13% | 0% | 29% |  |
| FILUSDT | 12% | 11% | 22% | 0% |  |
| APTUSDT | 12% | 11% | 27% | 0% |  |
| XRPUSDT | 11% | 12% | 0% | 26% |  |
| BNBUSDT | 11% | 12% | 30% | 0% |  |
| SOLUSDT | 11% | 12% | 0% | 28% |  |
| LINKUSDT | 11% | 12% | 26% | 0% |  |
| DOGEUSDT | 11% | 13% | 28% | 0% |  |
| ETCUSDT | 11% | 12% | 27% | 0% |  |
| XLMUSDT | 11% | 12% | 27% | 0% |  |
| SUIUSDT | 11% | 12% | 26% | 0% |  |
| 1000PEPEUSDT | 11% | 10% | 0% | 26% |  |
| INJUSDT | 11% | 10% | 23% | 0% |  |
| BCHUSDT | 10% | 11% | 0% | 27% |  |
| ARBUSDT | 10% | 11% | 26% | 0% |  |
| UNIUSDT | 10% | 11% | 25% | 0% |  |
| HBARUSDT | 10% | 12% | 27% | 0% |  |
| ETHUSDT | 10% | 12% | 0% | 28% |  |
| ATOMUSDT | 10% | 11% | 26% | 0% |  |
| DOTUSDT | 10% | 10% | 26% | 0% |  |
| ADAUSDT | 10% | 11% | 25% | 0% |  |
| SEIUSDT | 10% | 11% | 25% | 0% |  |
| AVAXUSDT | 10% | 12% | 0% | 25% |  |
| TIAUSDT | 10% | 9% | 23% | 0% |  |
| LTCUSDT | 9% | 11% | 0% | 26% |  |
| OPUSDT | 9% | 10% | 21% | 0% |  |
