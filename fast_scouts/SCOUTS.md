# Fast scouts (15-minute candles, 4-hour horizon) — forward record

Updated 2026-12-29 22:01 UTC. Predictions so far: 8441; scored (horizon passed): 8291. Current models trained to 2026-11-03; historical rows may use earlier models. Every prediction is written before its outcome is known. Information only: no bot trades these.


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
| UpScout | 10% to 20% | 11.6% | 4358 |
| UpScout | 20% to 30% | 18.9% | 434 |
| DownScout | up to 10% | 10.3% | 3287 |
| DownScout | 10% to 20% | 18.2% | 4283 |
| DownScout | 20% to 30% | 39.8% | 691 |

## Latest call (2026-12-29T21:45 UTC)

| coin | says up move 4h | says down move 4h | says trend turns up | says trend turns down | flags |
|---|---|---|---|---|---|
| WIFUSDT | 23% | 20% | 0% | 32% |  |
| XRPUSDT | 14% | 11% | 0% | 22% |  |
| TRXUSDT | 13% | 10% | 0% | 22% |  |
| NEARUSDT | 12% | 11% | 26% | 0% |  |
| AAVEUSDT | 12% | 10% | 31% | 0% |  |
| 1000PEPEUSDT | 12% | 11% | 0% | 24% |  |
| SOLUSDT | 11% | 11% | 0% | 22% |  |
| DOTUSDT | 11% | 10% | 22% | 0% |  |
| OPUSDT | 11% | 10% | 20% | 0% |  |
| SEIUSDT | 11% | 10% | 25% | 0% |  |
| ATOMUSDT | 11% | 11% | 25% | 0% |  |
| APTUSDT | 10% | 10% | 0% | 21% |  |
| TIAUSDT | 10% | 10% | 24% | 0% |  |
| ARBUSDT | 10% | 10% | 29% | 0% |  |
| FILUSDT | 10% | 10% | 26% | 0% |  |
| ADAUSDT | 10% | 10% | 0% | 23% |  |
| XLMUSDT | 10% | 10% | 0% | 23% |  |
| LTCUSDT | 10% | 10% | 25% | 0% |  |
| SUIUSDT | 10% | 10% | 24% | 0% |  |
| BNBUSDT | 10% | 11% | 0% | 22% |  |
| ETCUSDT | 10% | 10% | 0% | 22% |  |
| INJUSDT | 9% | 10% | 0% | 21% |  |
| BTCUSDT | 9% | 10% | 0% | 23% |  |
| DOGEUSDT | 9% | 10% | 0% | 23% |  |
| BCHUSDT | 9% | 10% | 0% | 21% |  |
| AVAXUSDT | 9% | 10% | 25% | 0% |  |
| HBARUSDT | 8% | 11% | 23% | 0% |  |
| LINKUSDT | 8% | 10% | 23% | 0% |  |
| ETHUSDT | 8% | 10% | 0% | 23% |  |
| UNIUSDT | 7% | 9% | 24% | 0% |  |
