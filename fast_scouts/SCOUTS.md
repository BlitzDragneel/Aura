# Fast scouts (15-minute candles, 4-hour horizon) — forward record

Updated 2026-12-31 23:01 UTC. Predictions so far: 10121; scored (horizon passed): 9941. Current models trained to 2026-11-03; historical rows may use earlier models. Every prediction is written before its outcome is known. Information only: no bot trades these.


Prospective paper markouts: prospective_fastup_summary.json (separate hashed model cohorts; no real fills).
| Scout | forward AUC | flagged calls | hit rate when flagged | base rate | paper P&L of flags after costs |
|---|---|---|---|---|---|
| UpScout | 0.571 | 210 | 20.0% | 12.2% | -38 bp/trade |
| DownScout | 0.675 | 122 | 41.0% | 17.0% | -18 bp/trade |

Skill is real only if forward AUC stays above 0.55 and flagged hit rates stay above the base rate over hundreds of scored calls (history: UpScout AUC 0.61, DownScout 0.57 in 2025–26).

## What it said, and what came

| Scout | it said | it came | scored |
|---|---|---|---|
| UpScout | up to 10% | 8.8% | 3758 |
| UpScout | 10% to 20% | 13.9% | 5638 |
| UpScout | 20% to 30% | 19.3% | 476 |
| DownScout | up to 10% | 9.9% | 3798 |
| DownScout | 10% to 20% | 18.9% | 5348 |
| DownScout | 20% to 30% | 39.7% | 765 |

## Latest call (2026-12-31T22:45 UTC)

| coin | says up move 4h | says down move 4h | says trend turns up | says trend turns down | flags |
|---|---|---|---|---|---|
| TRXUSDT | 12% | 9% | 29% | 0% |  |
| FILUSDT | 11% | 9% | 0% | 20% |  |
| XLMUSDT | 11% | 9% | 0% | 19% |  |
| INJUSDT | 11% | 9% | 0% | 20% |  |
| 1000PEPEUSDT | 11% | 8% | 0% | 20% |  |
| ETHUSDT | 10% | 10% | 0% | 21% |  |
| DOTUSDT | 10% | 8% | 0% | 20% |  |
| SOLUSDT | 10% | 10% | 0% | 18% |  |
| LINKUSDT | 10% | 9% | 0% | 21% |  |
| WIFUSDT | 10% | 9% | 0% | 18% |  |
| APTUSDT | 10% | 8% | 0% | 19% |  |
| HBARUSDT | 10% | 9% | 0% | 22% |  |
| BNBUSDT | 10% | 10% | 0% | 21% |  |
| ATOMUSDT | 10% | 7% | 0% | 18% |  |
| SUIUSDT | 9% | 9% | 0% | 19% |  |
| XRPUSDT | 9% | 10% | 0% | 19% |  |
| LTCUSDT | 9% | 9% | 0% | 22% |  |
| OPUSDT | 9% | 7% | 0% | 20% |  |
| BCHUSDT | 9% | 9% | 0% | 19% |  |
| AAVEUSDT | 9% | 9% | 0% | 21% |  |
| SEIUSDT | 9% | 8% | 0% | 19% |  |
| AVAXUSDT | 9% | 9% | 0% | 19% |  |
| DOGEUSDT | 9% | 9% | 0% | 21% |  |
| ADAUSDT | 9% | 9% | 0% | 22% |  |
| TIAUSDT | 8% | 9% | 0% | 19% |  |
| BTCUSDT | 8% | 9% | 0% | 20% |  |
| ARBUSDT | 8% | 8% | 0% | 22% |  |
| ETCUSDT | 8% | 9% | 0% | 19% |  |
| UNIUSDT | 8% | 9% | 0% | 20% |  |
| NEARUSDT | 7% | 7% | 0% | 19% |  |
