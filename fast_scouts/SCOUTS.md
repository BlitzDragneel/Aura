# Fast scouts (15-minute candles, 4-hour horizon) — forward record

Updated 2026-12-28 21:01 UTC. Predictions so far: 7601; scored (horizon passed): 7391. Current models trained to 2026-11-03; historical rows may use earlier models. Every prediction is written before its outcome is known. Information only: no bot trades these.


Prospective paper markouts: prospective_fastup_summary.json (separate hashed model cohorts; no real fills).
| Scout | forward AUC | flagged calls | hit rate when flagged | base rate | paper P&L of flags after costs |
|---|---|---|---|---|---|
| UpScout | 0.571 | 206 | 19.9% | 10.1% | -39 bp/trade |
| DownScout | 0.686 | 117 | 42.7% | 17.5% | -15 bp/trade |

Skill is real only if forward AUC stays above 0.55 and flagged hit rates stay above the base rate over hundreds of scored calls (history: UpScout AUC 0.61, DownScout 0.57 in 2025–26).

## What it said, and what came

| Scout | it said | it came | scored |
|---|---|---|---|
| UpScout | up to 10% | 8.0% | 3306 |
| UpScout | 10% to 20% | 11.0% | 3594 |
| UpScout | 20% to 30% | 19.0% | 422 |
| DownScout | up to 10% | 9.7% | 3208 |
| DownScout | 10% to 20% | 20.1% | 3485 |
| DownScout | 20% to 30% | 41.0% | 668 |

## Latest call (2026-12-28T20:45 UTC)

| coin | says up move 4h | says down move 4h | says trend turns up | says trend turns down | flags |
|---|---|---|---|---|---|
| TRXUSDT | 20% | 16% | 0% | 28% |  |
| ARBUSDT | 17% | 14% | 0% | 26% |  |
| ADAUSDT | 16% | 15% | 0% | 27% |  |
| SUIUSDT | 15% | 15% | 31% | 0% |  |
| OPUSDT | 13% | 15% | 0% | 27% |  |
| HBARUSDT | 13% | 13% | 0% | 25% |  |
| ATOMUSDT | 13% | 14% | 0% | 27% |  |
| FILUSDT | 13% | 14% | 29% | 0% |  |
| DOGEUSDT | 13% | 14% | 30% | 0% |  |
| ETCUSDT | 13% | 13% | 29% | 0% |  |
| TIAUSDT | 12% | 13% | 30% | 0% |  |
| XLMUSDT | 12% | 13% | 0% | 26% |  |
| SOLUSDT | 12% | 12% | 0% | 26% |  |
| INJUSDT | 12% | 12% | 30% | 0% |  |
| DOTUSDT | 12% | 13% | 31% | 0% |  |
| XRPUSDT | 12% | 14% | 0% | 26% |  |
| LINKUSDT | 12% | 14% | 24% | 0% |  |
| BCHUSDT | 11% | 13% | 0% | 23% |  |
| SEIUSDT | 11% | 14% | 0% | 25% |  |
| APTUSDT | 11% | 13% | 28% | 0% |  |
| AAVEUSDT | 11% | 12% | 0% | 26% |  |
| ETHUSDT | 10% | 12% | 0% | 25% |  |
| AVAXUSDT | 10% | 13% | 0% | 25% |  |
| LTCUSDT | 10% | 15% | 27% | 0% |  |
| BNBUSDT | 10% | 12% | 0% | 25% |  |
| WIFUSDT | 10% | 12% | 28% | 0% |  |
| NEARUSDT | 10% | 11% | 0% | 25% |  |
| BTCUSDT | 10% | 10% | 0% | 23% |  |
| UNIUSDT | 9% | 11% | 0% | 24% |  |
| 1000PEPEUSDT | 9% | 11% | 0% | 25% |  |
