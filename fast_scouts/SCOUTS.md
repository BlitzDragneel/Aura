# Fast scouts (15-minute candles, 4-hour horizon) — forward record

Updated 2026-12-30 08:01 UTC. Predictions so far: 8801; scored (horizon passed): 8651. Current models trained to 2026-11-03; historical rows may use earlier models. Every prediction is written before its outcome is known. Information only: no bot trades these.


Prospective paper markouts: prospective_fastup_summary.json (separate hashed model cohorts; no real fills).
| Scout | forward AUC | flagged calls | hit rate when flagged | base rate | paper P&L of flags after costs |
|---|---|---|---|---|---|
| UpScout | 0.565 | 209 | 19.6% | 10.9% | -39 bp/trade |
| DownScout | 0.663 | 117 | 42.7% | 16.2% | -15 bp/trade |

Skill is real only if forward AUC stays above 0.55 and flagged hit rates stay above the base rate over hundreds of scored calls (history: UpScout AUC 0.61, DownScout 0.57 in 2025–26).

## What it said, and what came

| Scout | it said | it came | scored |
|---|---|---|---|
| UpScout | up to 10% | 8.4% | 3564 |
| UpScout | 10% to 20% | 11.9% | 4579 |
| UpScout | 20% to 30% | 19.1% | 439 |
| DownScout | up to 10% | 10.1% | 3356 |
| DownScout | 10% to 20% | 17.2% | 4571 |
| DownScout | 20% to 30% | 39.9% | 694 |

## Latest call (2026-12-30T07:45 UTC)

| coin | says up move 4h | says down move 4h | says trend turns up | says trend turns down | flags |
|---|---|---|---|---|---|
| NEARUSDT | 17% | 16% | 0% | 30% |  |
| WIFUSDT | 17% | 16% | 0% | 33% |  |
| INJUSDT | 16% | 13% | 0% | 28% |  |
| DOTUSDT | 15% | 11% | 0% | 27% |  |
| HBARUSDT | 15% | 13% | 0% | 28% |  |
| 1000PEPEUSDT | 15% | 10% | 0% | 25% |  |
| TIAUSDT | 14% | 14% | 0% | 29% |  |
| ETHUSDT | 14% | 10% | 0% | 24% |  |
| ETCUSDT | 14% | 13% | 0% | 28% |  |
| SUIUSDT | 14% | 11% | 0% | 27% |  |
| XRPUSDT | 14% | 10% | 0% | 25% |  |
| BCHUSDT | 14% | 11% | 0% | 26% |  |
| BNBUSDT | 14% | 11% | 0% | 26% |  |
| SOLUSDT | 14% | 9% | 0% | 23% |  |
| FILUSDT | 14% | 10% | 0% | 27% |  |
| ARBUSDT | 14% | 11% | 0% | 26% |  |
| APTUSDT | 14% | 11% | 0% | 27% |  |
| AVAXUSDT | 13% | 10% | 0% | 25% |  |
| SEIUSDT | 13% | 11% | 0% | 26% |  |
| ADAUSDT | 13% | 9% | 0% | 24% |  |
| BTCUSDT | 13% | 9% | 0% | 23% |  |
| DOGEUSDT | 13% | 9% | 0% | 24% |  |
| LINKUSDT | 13% | 11% | 0% | 25% |  |
| XLMUSDT | 13% | 10% | 0% | 23% |  |
| OPUSDT | 12% | 10% | 0% | 25% |  |
| TRXUSDT | 12% | 8% | 26% | 0% |  |
| ATOMUSDT | 12% | 9% | 0% | 24% |  |
| LTCUSDT | 10% | 12% | 0% | 26% |  |
| UNIUSDT | 10% | 9% | 0% | 24% |  |
| AAVEUSDT | 10% | 10% | 0% | 26% |  |
