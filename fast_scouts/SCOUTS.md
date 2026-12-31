# Fast scouts (15-minute candles, 4-hour horizon) — forward record

Updated 2026-12-31 01:01 UTC. Predictions so far: 9371; scored (horizon passed): 9221. Current models trained to 2026-11-03; historical rows may use earlier models. Every prediction is written before its outcome is known. Information only: no bot trades these.


Prospective paper markouts: prospective_fastup_summary.json (separate hashed model cohorts; no real fills).
| Scout | forward AUC | flagged calls | hit rate when flagged | base rate | paper P&L of flags after costs |
|---|---|---|---|---|---|
| UpScout | 0.559 | 210 | 20.0% | 12.1% | -38 bp/trade |
| DownScout | 0.665 | 121 | 41.3% | 16.3% | -18 bp/trade |

Skill is real only if forward AUC stays above 0.55 and flagged hit rates stay above the base rate over hundreds of scored calls (history: UpScout AUC 0.61, DownScout 0.57 in 2025–26).

## What it said, and what came

| Scout | it said | it came | scored |
|---|---|---|---|
| UpScout | up to 10% | 9.1% | 3603 |
| UpScout | 10% to 20% | 13.6% | 5085 |
| UpScout | 20% to 30% | 18.3% | 464 |
| DownScout | up to 10% | 9.9% | 3466 |
| DownScout | 10% to 20% | 17.4% | 4983 |
| DownScout | 20% to 30% | 38.7% | 742 |

## Latest call (2026-12-31T00:45 UTC)

| coin | says up move 4h | says down move 4h | says trend turns up | says trend turns down | flags |
|---|---|---|---|---|---|
| TRXUSDT | 17% | 8% | 38% | 0% | TURN↑ |
| BNBUSDT | 16% | 12% | 0% | 30% |  |
| ETHUSDT | 16% | 12% | 0% | 29% |  |
| BCHUSDT | 16% | 13% | 0% | 29% |  |
| LTCUSDT | 15% | 13% | 0% | 32% |  |
| AVAXUSDT | 15% | 13% | 0% | 32% |  |
| ADAUSDT | 15% | 13% | 0% | 29% |  |
| SUIUSDT | 14% | 15% | 0% | 35% |  |
| ATOMUSDT | 14% | 12% | 0% | 30% |  |
| XLMUSDT | 14% | 14% | 0% | 34% |  |
| SOLUSDT | 14% | 12% | 0% | 31% |  |
| BTCUSDT | 14% | 10% | 0% | 28% |  |
| XRPUSDT | 14% | 12% | 0% | 34% |  |
| LINKUSDT | 14% | 14% | 0% | 32% |  |
| INJUSDT | 14% | 12% | 0% | 30% |  |
| 1000PEPEUSDT | 14% | 12% | 0% | 28% |  |
| AAVEUSDT | 14% | 11% | 0% | 30% |  |
| HBARUSDT | 13% | 13% | 0% | 35% |  |
| ARBUSDT | 12% | 16% | 0% | 34% |  |
| OPUSDT | 12% | 11% | 0% | 29% |  |
| DOTUSDT | 12% | 11% | 0% | 29% |  |
| DOGEUSDT | 12% | 11% | 0% | 34% |  |
| ETCUSDT | 12% | 11% | 0% | 30% |  |
| SEIUSDT | 11% | 10% | 0% | 29% |  |
| UNIUSDT | 11% | 10% | 0% | 29% |  |
| NEARUSDT | 11% | 9% | 0% | 32% |  |
| APTUSDT | 11% | 11% | 0% | 35% |  |
| FILUSDT | 11% | 10% | 0% | 29% |  |
| TIAUSDT | 11% | 12% | 0% | 30% |  |
| WIFUSDT | 8% | 10% | 0% | 30% |  |
