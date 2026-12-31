# Fast scouts (15-minute candles, 4-hour horizon) — forward record

Updated 2026-12-31 17:01 UTC. Predictions so far: 9911; scored (horizon passed): 9731. Current models trained to 2026-11-03; historical rows may use earlier models. Every prediction is written before its outcome is known. Information only: no bot trades these.


Prospective paper markouts: prospective_fastup_summary.json (separate hashed model cohorts; no real fills).
| Scout | forward AUC | flagged calls | hit rate when flagged | base rate | paper P&L of flags after costs |
|---|---|---|---|---|---|
| UpScout | 0.574 | 210 | 20.0% | 12.5% | -38 bp/trade |
| DownScout | 0.670 | 122 | 41.0% | 16.5% | -18 bp/trade |

Skill is real only if forward AUC stays above 0.55 and flagged hit rates stay above the base rate over hundreds of scored calls (history: UpScout AUC 0.61, DownScout 0.57 in 2025–26).

## What it said, and what came

| Scout | it said | it came | scored |
|---|---|---|---|
| UpScout | up to 10% | 8.9% | 3714 |
| UpScout | 10% to 20% | 14.3% | 5472 |
| UpScout | 20% to 30% | 19.3% | 476 |
| DownScout | up to 10% | 10.0% | 3756 |
| DownScout | 10% to 20% | 17.8% | 5189 |
| DownScout | 20% to 30% | 39.6% | 756 |

## Latest call (2026-12-31T16:45 UTC)

| coin | says up move 4h | says down move 4h | says trend turns up | says trend turns down | flags |
|---|---|---|---|---|---|
| TRXUSDT | 16% | 13% | 35% | 0% |  |
| APTUSDT | 15% | 15% | 32% | 0% |  |
| SEIUSDT | 15% | 15% | 32% | 0% |  |
| ETCUSDT | 15% | 17% | 32% | 0% |  |
| SOLUSDT | 14% | 15% | 31% | 0% |  |
| BNBUSDT | 14% | 16% | 31% | 0% |  |
| BTCUSDT | 14% | 18% | 31% | 0% |  |
| XLMUSDT | 14% | 14% | 32% | 0% |  |
| LTCUSDT | 14% | 17% | 29% | 0% |  |
| LINKUSDT | 13% | 16% | 30% | 0% |  |
| AVAXUSDT | 13% | 14% | 31% | 0% |  |
| HBARUSDT | 13% | 16% | 29% | 0% |  |
| TIAUSDT | 13% | 13% | 33% | 0% |  |
| ADAUSDT | 13% | 14% | 33% | 0% |  |
| XRPUSDT | 13% | 16% | 31% | 0% |  |
| INJUSDT | 13% | 12% | 31% | 0% |  |
| ARBUSDT | 12% | 13% | 30% | 0% |  |
| DOTUSDT | 12% | 13% | 30% | 0% |  |
| NEARUSDT | 12% | 11% | 29% | 0% |  |
| DOGEUSDT | 12% | 14% | 30% | 0% |  |
| ETHUSDT | 12% | 17% | 31% | 0% |  |
| ATOMUSDT | 12% | 11% | 33% | 0% |  |
| SUIUSDT | 11% | 12% | 29% | 0% |  |
| BCHUSDT | 11% | 13% | 30% | 0% |  |
| FILUSDT | 11% | 12% | 30% | 0% |  |
| 1000PEPEUSDT | 11% | 11% | 30% | 0% |  |
| WIFUSDT | 11% | 11% | 32% | 0% |  |
| OPUSDT | 10% | 10% | 31% | 0% |  |
| AAVEUSDT | 10% | 12% | 29% | 0% |  |
| UNIUSDT | 10% | 11% | 30% | 0% |  |
