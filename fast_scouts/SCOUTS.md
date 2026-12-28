# Fast scouts (15-minute candles, 4-hour horizon) — forward record

Updated 2026-12-28 19:01 UTC. Predictions so far: 7541; scored (horizon passed): 7331. Current models trained to 2026-11-03; historical rows may use earlier models. Every prediction is written before its outcome is known. Information only: no bot trades these.


Prospective paper markouts: prospective_fastup_summary.json (separate hashed model cohorts; no real fills).
| Scout | forward AUC | flagged calls | hit rate when flagged | base rate | paper P&L of flags after costs |
|---|---|---|---|---|---|
| UpScout | 0.574 | 206 | 19.9% | 10.2% | -39 bp/trade |
| DownScout | 0.689 | 117 | 42.7% | 17.6% | -15 bp/trade |

Skill is real only if forward AUC stays above 0.55 and flagged hit rates stay above the base rate over hundreds of scored calls (history: UpScout AUC 0.61, DownScout 0.57 in 2025–26).

## What it said, and what came

| Scout | it said | it came | scored |
|---|---|---|---|
| UpScout | up to 10% | 8.0% | 3306 |
| UpScout | 10% to 20% | 11.1% | 3539 |
| UpScout | 20% to 30% | 18.9% | 417 |
| DownScout | up to 10% | 9.7% | 3208 |
| DownScout | 10% to 20% | 20.4% | 3431 |
| DownScout | 20% to 30% | 41.4% | 662 |

## Latest call (2026-12-28T18:45 UTC)

| coin | says up move 4h | says down move 4h | says trend turns up | says trend turns down | flags |
|---|---|---|---|---|---|
| TRXUSDT | 18% | 15% | 0% | 27% |  |
| ATOMUSDT | 15% | 15% | 31% | 0% |  |
| LTCUSDT | 15% | 16% | 32% | 0% |  |
| BNBUSDT | 14% | 14% | 0% | 24% |  |
| WIFUSDT | 14% | 14% | 31% | 0% |  |
| AVAXUSDT | 13% | 14% | 32% | 0% |  |
| DOTUSDT | 12% | 13% | 29% | 0% |  |
| BCHUSDT | 12% | 13% | 0% | 26% |  |
| OPUSDT | 12% | 15% | 29% | 0% |  |
| XRPUSDT | 12% | 15% | 28% | 0% |  |
| TIAUSDT | 12% | 13% | 30% | 0% |  |
| SEIUSDT | 12% | 15% | 28% | 0% |  |
| LINKUSDT | 12% | 15% | 30% | 0% |  |
| ADAUSDT | 12% | 13% | 31% | 0% |  |
| DOGEUSDT | 12% | 13% | 0% | 26% |  |
| 1000PEPEUSDT | 11% | 14% | 27% | 0% |  |
| INJUSDT | 11% | 14% | 32% | 0% |  |
| ETHUSDT | 11% | 13% | 0% | 25% |  |
| XLMUSDT | 11% | 14% | 0% | 25% |  |
| ARBUSDT | 11% | 14% | 0% | 26% |  |
| BTCUSDT | 11% | 13% | 29% | 0% |  |
| SUIUSDT | 11% | 14% | 28% | 0% |  |
| APTUSDT | 11% | 14% | 29% | 0% |  |
| SOLUSDT | 11% | 13% | 0% | 23% |  |
| ETCUSDT | 10% | 14% | 28% | 0% |  |
| FILUSDT | 10% | 14% | 26% | 0% |  |
| AAVEUSDT | 10% | 12% | 0% | 24% |  |
| HBARUSDT | 10% | 13% | 29% | 0% |  |
| NEARUSDT | 9% | 12% | 25% | 0% |  |
| UNIUSDT | 8% | 10% | 26% | 0% |  |
