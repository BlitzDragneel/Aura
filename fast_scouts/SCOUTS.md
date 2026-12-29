# Fast scouts (15-minute candles, 4-hour horizon) — forward record

Updated 2026-12-29 05:01 UTC. Predictions so far: 7871; scored (horizon passed): 7721. Current models trained to 2026-11-03; historical rows may use earlier models. Every prediction is written before its outcome is known. Information only: no bot trades these.


Prospective paper markouts: prospective_fastup_summary.json (separate hashed model cohorts; no real fills).
| Scout | forward AUC | flagged calls | hit rate when flagged | base rate | paper P&L of flags after costs |
|---|---|---|---|---|---|
| UpScout | 0.573 | 207 | 19.8% | 11.0% | -38 bp/trade |
| DownScout | 0.679 | 117 | 42.7% | 17.0% | -15 bp/trade |

Skill is real only if forward AUC stays above 0.55 and flagged hit rates stay above the base rate over hundreds of scored calls (history: UpScout AUC 0.61, DownScout 0.57 in 2025–26).

## What it said, and what came

| Scout | it said | it came | scored |
|---|---|---|---|
| UpScout | up to 10% | 8.2% | 3336 |
| UpScout | 10% to 20% | 12.4% | 3888 |
| UpScout | 20% to 30% | 18.9% | 428 |
| DownScout | up to 10% | 9.7% | 3212 |
| DownScout | 10% to 20% | 19.1% | 3810 |
| DownScout | 20% to 30% | 41.0% | 669 |

## Latest call (2026-12-29T04:45 UTC)

| coin | says up move 4h | says down move 4h | says trend turns up | says trend turns down | flags |
|---|---|---|---|---|---|
| TRXUSDT | 17% | 13% | 0% | 26% |  |
| INJUSDT | 12% | 10% | 0% | 25% |  |
| LINKUSDT | 12% | 9% | 0% | 23% |  |
| UNIUSDT | 11% | 10% | 0% | 26% |  |
| AAVEUSDT | 11% | 9% | 0% | 22% |  |
| NEARUSDT | 11% | 8% | 0% | 26% |  |
| HBARUSDT | 11% | 9% | 0% | 24% |  |
| FILUSDT | 11% | 8% | 0% | 22% |  |
| DOTUSDT | 10% | 9% | 0% | 22% |  |
| OPUSDT | 10% | 7% | 0% | 22% |  |
| SUIUSDT | 10% | 8% | 0% | 21% |  |
| SEIUSDT | 10% | 8% | 0% | 21% |  |
| BCHUSDT | 9% | 7% | 0% | 21% |  |
| LTCUSDT | 9% | 11% | 0% | 26% |  |
| ETCUSDT | 9% | 8% | 0% | 21% |  |
| BTCUSDT | 9% | 8% | 0% | 20% |  |
| APTUSDT | 9% | 7% | 0% | 20% |  |
| TIAUSDT | 9% | 7% | 0% | 19% |  |
| ARBUSDT | 9% | 7% | 0% | 21% |  |
| SOLUSDT | 9% | 7% | 0% | 19% |  |
| XLMUSDT | 9% | 8% | 0% | 21% |  |
| ATOMUSDT | 9% | 8% | 0% | 21% |  |
| BNBUSDT | 9% | 8% | 0% | 19% |  |
| ADAUSDT | 9% | 8% | 0% | 20% |  |
| ETHUSDT | 9% | 7% | 0% | 19% |  |
| XRPUSDT | 9% | 8% | 0% | 20% |  |
| DOGEUSDT | 8% | 7% | 0% | 20% |  |
| 1000PEPEUSDT | 8% | 7% | 0% | 19% |  |
| AVAXUSDT | 8% | 7% | 0% | 19% |  |
| WIFUSDT | 8% | 7% | 0% | 20% |  |
