# Fast scouts (15-minute candles, 4-hour horizon) — forward record

Updated 2026-12-28 18:01 UTC. Predictions so far: 7481; scored (horizon passed): 7301. Current models trained to 2026-11-03; historical rows may use earlier models. Every prediction is written before its outcome is known. Information only: no bot trades these.


Prospective paper markouts: prospective_fastup_summary.json (separate hashed model cohorts; no real fills).
| Scout | forward AUC | flagged calls | hit rate when flagged | base rate | paper P&L of flags after costs |
|---|---|---|---|---|---|
| UpScout | 0.575 | 206 | 19.9% | 10.2% | -39 bp/trade |
| DownScout | 0.691 | 116 | 43.1% | 17.6% | -15 bp/trade |

Skill is real only if forward AUC stays above 0.55 and flagged hit rates stay above the base rate over hundreds of scored calls (history: UpScout AUC 0.61, DownScout 0.57 in 2025–26).

## What it said, and what came

| Scout | it said | it came | scored |
|---|---|---|---|
| UpScout | up to 10% | 8.0% | 3306 |
| UpScout | 10% to 20% | 11.2% | 3512 |
| UpScout | 20% to 30% | 18.8% | 414 |
| DownScout | up to 10% | 9.7% | 3208 |
| DownScout | 10% to 20% | 20.5% | 3412 |
| DownScout | 20% to 30% | 42.1% | 651 |

## Latest call (2026-12-28T17:45 UTC)

| coin | says up move 4h | says down move 4h | says trend turns up | says trend turns down | flags |
|---|---|---|---|---|---|
| ATOMUSDT | 19% | 17% | 33% | 0% |  |
| TRXUSDT | 17% | 17% | 0% | 27% |  |
| APTUSDT | 17% | 15% | 30% | 0% |  |
| SUIUSDT | 17% | 17% | 30% | 0% |  |
| OPUSDT | 16% | 17% | 29% | 0% |  |
| INJUSDT | 16% | 15% | 30% | 0% |  |
| BCHUSDT | 16% | 14% | 31% | 0% |  |
| XLMUSDT | 16% | 16% | 30% | 0% |  |
| AVAXUSDT | 16% | 15% | 33% | 0% |  |
| WIFUSDT | 15% | 15% | 32% | 0% |  |
| LTCUSDT | 15% | 18% | 32% | 0% |  |
| XRPUSDT | 15% | 16% | 31% | 0% |  |
| TIAUSDT | 15% | 15% | 32% | 0% |  |
| BNBUSDT | 14% | 14% | 0% | 25% |  |
| LINKUSDT | 14% | 15% | 31% | 0% |  |
| SEIUSDT | 14% | 17% | 30% | 0% |  |
| 1000PEPEUSDT | 14% | 15% | 32% | 0% |  |
| ADAUSDT | 14% | 14% | 31% | 0% |  |
| DOTUSDT | 13% | 14% | 30% | 0% |  |
| ETHUSDT | 13% | 14% | 0% | 26% |  |
| SOLUSDT | 12% | 14% | 22% | 0% |  |
| FILUSDT | 12% | 14% | 26% | 0% |  |
| BTCUSDT | 12% | 14% | 27% | 0% |  |
| ARBUSDT | 12% | 14% | 27% | 0% |  |
| ETCUSDT | 12% | 15% | 27% | 0% |  |
| DOGEUSDT | 12% | 14% | 29% | 0% |  |
| HBARUSDT | 11% | 15% | 29% | 0% |  |
| AAVEUSDT | 11% | 13% | 24% | 0% |  |
| NEARUSDT | 10% | 13% | 31% | 0% |  |
| UNIUSDT | 10% | 12% | 26% | 0% |  |
