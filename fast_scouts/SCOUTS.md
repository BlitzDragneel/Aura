# Fast scouts (15-minute candles, 4-hour horizon) — forward record

Updated 2026-12-28 22:01 UTC. Predictions so far: 7631; scored (horizon passed): 7421. Current models trained to 2026-11-03; historical rows may use earlier models. Every prediction is written before its outcome is known. Information only: no bot trades these.


Prospective paper markouts: prospective_fastup_summary.json (separate hashed model cohorts; no real fills).
| Scout | forward AUC | flagged calls | hit rate when flagged | base rate | paper P&L of flags after costs |
|---|---|---|---|---|---|
| UpScout | 0.571 | 206 | 19.9% | 10.1% | -39 bp/trade |
| DownScout | 0.685 | 117 | 42.7% | 17.4% | -15 bp/trade |

Skill is real only if forward AUC stays above 0.55 and flagged hit rates stay above the base rate over hundreds of scored calls (history: UpScout AUC 0.61, DownScout 0.57 in 2025–26).

## What it said, and what came

| Scout | it said | it came | scored |
|---|---|---|---|
| UpScout | up to 10% | 8.0% | 3306 |
| UpScout | 10% to 20% | 10.9% | 3624 |
| UpScout | 20% to 30% | 19.0% | 422 |
| DownScout | up to 10% | 9.7% | 3208 |
| DownScout | 10% to 20% | 19.9% | 3515 |
| DownScout | 20% to 30% | 41.0% | 668 |

## Latest call (2026-12-28T21:45 UTC)

| coin | says up move 4h | says down move 4h | says trend turns up | says trend turns down | flags |
|---|---|---|---|---|---|
| TRXUSDT | 20% | 15% | 0% | 28% |  |
| ARBUSDT | 17% | 13% | 0% | 25% |  |
| SEIUSDT | 15% | 15% | 0% | 27% |  |
| ETHUSDT | 15% | 13% | 0% | 25% |  |
| AVAXUSDT | 14% | 14% | 0% | 25% |  |
| AAVEUSDT | 14% | 13% | 0% | 25% |  |
| ATOMUSDT | 14% | 14% | 28% | 0% |  |
| HBARUSDT | 14% | 13% | 0% | 26% |  |
| SOLUSDT | 13% | 13% | 0% | 25% |  |
| BCHUSDT | 13% | 13% | 30% | 0% |  |
| DOTUSDT | 13% | 12% | 30% | 0% |  |
| DOGEUSDT | 13% | 13% | 32% | 0% |  |
| ADAUSDT | 13% | 14% | 29% | 0% |  |
| ETCUSDT | 13% | 13% | 27% | 0% |  |
| BNBUSDT | 12% | 14% | 0% | 26% |  |
| NEARUSDT | 12% | 11% | 0% | 24% |  |
| OPUSDT | 12% | 13% | 28% | 0% |  |
| XRPUSDT | 12% | 14% | 0% | 26% |  |
| APTUSDT | 12% | 12% | 28% | 0% |  |
| INJUSDT | 11% | 12% | 27% | 0% |  |
| UNIUSDT | 11% | 12% | 0% | 28% |  |
| XLMUSDT | 11% | 13% | 0% | 25% |  |
| BTCUSDT | 11% | 11% | 0% | 23% |  |
| LINKUSDT | 11% | 13% | 0% | 24% |  |
| 1000PEPEUSDT | 11% | 12% | 0% | 24% |  |
| SUIUSDT | 11% | 13% | 28% | 0% |  |
| FILUSDT | 10% | 13% | 28% | 0% |  |
| TIAUSDT | 10% | 11% | 0% | 24% |  |
| WIFUSDT | 10% | 12% | 27% | 0% |  |
| LTCUSDT | 10% | 14% | 28% | 0% |  |
