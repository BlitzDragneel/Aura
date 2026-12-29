# Fast scouts (15-minute candles, 4-hour horizon) — forward record

Updated 2026-12-29 23:01 UTC. Predictions so far: 8471; scored (horizon passed): 8321. Current models trained to 2026-11-03; historical rows may use earlier models. Every prediction is written before its outcome is known. Information only: no bot trades these.


Prospective paper markouts: prospective_fastup_summary.json (separate hashed model cohorts; no real fills).
| Scout | forward AUC | flagged calls | hit rate when flagged | base rate | paper P&L of flags after costs |
|---|---|---|---|---|---|
| UpScout | 0.569 | 208 | 19.7% | 10.5% | -38 bp/trade |
| DownScout | 0.662 | 117 | 42.7% | 16.8% | -15 bp/trade |

Skill is real only if forward AUC stays above 0.55 and flagged hit rates stay above the base rate over hundreds of scored calls (history: UpScout AUC 0.61, DownScout 0.57 in 2025–26).

## What it said, and what came

| Scout | it said | it came | scored |
|---|---|---|---|
| UpScout | up to 10% | 8.0% | 3430 |
| UpScout | 10% to 20% | 11.5% | 4387 |
| UpScout | 20% to 30% | 19.1% | 435 |
| DownScout | up to 10% | 10.3% | 3289 |
| DownScout | 10% to 20% | 18.1% | 4311 |
| DownScout | 20% to 30% | 39.8% | 691 |

## Latest call (2026-12-29T22:45 UTC)

| coin | says up move 4h | says down move 4h | says trend turns up | says trend turns down | flags |
|---|---|---|---|---|---|
| WIFUSDT | 25% | 22% | 0% | 34% | UP |
| SOLUSDT | 13% | 12% | 0% | 24% |  |
| AVAXUSDT | 13% | 14% | 0% | 28% |  |
| TRXUSDT | 13% | 11% | 30% | 0% |  |
| NEARUSDT | 13% | 12% | 0% | 26% |  |
| DOTUSDT | 12% | 11% | 0% | 23% |  |
| XRPUSDT | 12% | 12% | 0% | 23% |  |
| 1000PEPEUSDT | 12% | 12% | 0% | 25% |  |
| SEIUSDT | 12% | 12% | 0% | 24% |  |
| ATOMUSDT | 12% | 11% | 0% | 23% |  |
| XLMUSDT | 11% | 12% | 0% | 24% |  |
| FILUSDT | 11% | 10% | 0% | 22% |  |
| APTUSDT | 11% | 12% | 0% | 24% |  |
| TIAUSDT | 11% | 11% | 0% | 22% |  |
| SUIUSDT | 11% | 12% | 0% | 24% |  |
| AAVEUSDT | 11% | 10% | 29% | 0% |  |
| BNBUSDT | 10% | 12% | 0% | 23% |  |
| ETCUSDT | 10% | 12% | 0% | 24% |  |
| INJUSDT | 10% | 11% | 0% | 25% |  |
| ADAUSDT | 10% | 12% | 0% | 23% |  |
| LTCUSDT | 10% | 11% | 0% | 25% |  |
| OPUSDT | 10% | 11% | 0% | 25% |  |
| BCHUSDT | 9% | 11% | 0% | 23% |  |
| BTCUSDT | 9% | 10% | 0% | 24% |  |
| HBARUSDT | 9% | 13% | 0% | 26% |  |
| DOGEUSDT | 9% | 11% | 0% | 24% |  |
| ETHUSDT | 9% | 11% | 0% | 24% |  |
| ARBUSDT | 9% | 11% | 0% | 22% |  |
| LINKUSDT | 8% | 11% | 0% | 26% |  |
| UNIUSDT | 8% | 10% | 0% | 25% |  |
