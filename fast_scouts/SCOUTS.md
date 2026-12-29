# Fast scouts (15-minute candles, 4-hour horizon) — forward record

Updated 2026-12-29 12:01 UTC. Predictions so far: 8111; scored (horizon passed): 7931. Current models trained to 2026-11-03; historical rows may use earlier models. Every prediction is written before its outcome is known. Information only: no bot trades these.


Prospective paper markouts: prospective_fastup_summary.json (separate hashed model cohorts; no real fills).
| Scout | forward AUC | flagged calls | hit rate when flagged | base rate | paper P&L of flags after costs |
|---|---|---|---|---|---|
| UpScout | 0.575 | 207 | 19.8% | 10.9% | -38 bp/trade |
| DownScout | 0.672 | 117 | 42.7% | 17.0% | -15 bp/trade |

Skill is real only if forward AUC stays above 0.55 and flagged hit rates stay above the base rate over hundreds of scored calls (history: UpScout AUC 0.61, DownScout 0.57 in 2025–26).

## What it said, and what came

| Scout | it said | it came | scored |
|---|---|---|---|
| UpScout | up to 10% | 8.1% | 3409 |
| UpScout | 10% to 20% | 12.3% | 4024 |
| UpScout | 20% to 30% | 18.9% | 429 |
| DownScout | up to 10% | 10.3% | 3278 |
| DownScout | 10% to 20% | 18.6% | 3954 |
| DownScout | 20% to 30% | 41.0% | 669 |

## Latest call (2026-12-29T11:45 UTC)

| coin | says up move 4h | says down move 4h | says trend turns up | says trend turns down | flags |
|---|---|---|---|---|---|
| TRXUSDT | 24% | 21% | 0% | 36% | UP |
| XRPUSDT | 18% | 19% | 30% | 0% |  |
| FILUSDT | 18% | 19% | 0% | 35% |  |
| TIAUSDT | 16% | 19% | 31% | 0% |  |
| SEIUSDT | 16% | 17% | 33% | 0% |  |
| DOGEUSDT | 16% | 17% | 31% | 0% |  |
| INJUSDT | 16% | 17% | 31% | 0% |  |
| OPUSDT | 15% | 18% | 32% | 0% |  |
| HBARUSDT | 15% | 17% | 29% | 0% |  |
| XLMUSDT | 15% | 17% | 29% | 0% |  |
| ADAUSDT | 15% | 18% | 29% | 0% |  |
| 1000PEPEUSDT | 15% | 17% | 28% | 0% |  |
| LTCUSDT | 15% | 19% | 0% | 31% |  |
| SOLUSDT | 15% | 19% | 29% | 0% |  |
| AVAXUSDT | 15% | 18% | 30% | 0% |  |
| UNIUSDT | 15% | 18% | 30% | 0% |  |
| ETCUSDT | 15% | 19% | 29% | 0% |  |
| BTCUSDT | 15% | 19% | 28% | 0% |  |
| AAVEUSDT | 15% | 19% | 28% | 0% |  |
| ATOMUSDT | 14% | 19% | 30% | 0% |  |
| SUIUSDT | 14% | 18% | 29% | 0% |  |
| DOTUSDT | 14% | 18% | 29% | 0% |  |
| APTUSDT | 14% | 18% | 28% | 0% |  |
| NEARUSDT | 14% | 16% | 0% | 29% |  |
| BNBUSDT | 14% | 20% | 27% | 0% |  |
| ETHUSDT | 14% | 18% | 28% | 0% |  |
| WIFUSDT | 14% | 18% | 29% | 0% |  |
| ARBUSDT | 14% | 19% | 28% | 0% |  |
| LINKUSDT | 14% | 18% | 27% | 0% |  |
| BCHUSDT | 13% | 16% | 26% | 0% |  |
