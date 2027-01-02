# Fast scouts (15-minute candles, 4-hour horizon) — forward record

Updated 2027-01-02 01:01 UTC. Predictions so far: 10991; scored (horizon passed): 10811. Current models trained to 2026-11-03; historical rows may use earlier models. Every prediction is written before its outcome is known. Information only: no bot trades these.


Prospective paper markouts: prospective_fastup_summary.json (separate hashed model cohorts; no real fills).
| Scout | forward AUC | flagged calls | hit rate when flagged | base rate | paper P&L of flags after costs |
|---|---|---|---|---|---|
| UpScout | 0.568 | 215 | 19.5% | 11.8% | -38 bp/trade |
| DownScout | 0.671 | 123 | 41.5% | 16.9% | -15 bp/trade |

Skill is real only if forward AUC stays above 0.55 and flagged hit rates stay above the base rate over hundreds of scored calls (history: UpScout AUC 0.61, DownScout 0.57 in 2025–26).

## What it said, and what came

| Scout | it said | it came | scored |
|---|---|---|---|
| UpScout | up to 10% | 8.9% | 4292 |
| UpScout | 10% to 20% | 13.4% | 5950 |
| UpScout | 20% to 30% | 18.4% | 499 |
| DownScout | up to 10% | 9.9% | 4351 |
| DownScout | 10% to 20% | 19.3% | 5638 |
| DownScout | 20% to 30% | 39.0% | 792 |

## Latest call (2027-01-02T00:45 UTC)

| coin | says up move 4h | says down move 4h | says trend turns up | says trend turns down | flags |
|---|---|---|---|---|---|
| ETCUSDT | 18% | 11% | 41% | 0% | TURN↑ |
| XRPUSDT | 11% | 10% | 39% | 0% | TURN↑ |
| LTCUSDT | 11% | 11% | 36% | 0% |  |
| TRXUSDT | 10% | 7% | 30% | 0% |  |
| UNIUSDT | 10% | 8% | 37% | 0% | TURN↑ |
| INJUSDT | 10% | 9% | 34% | 0% |  |
| ADAUSDT | 10% | 8% | 34% | 0% |  |
| BCHUSDT | 10% | 8% | 37% | 0% | TURN↑ |
| ETHUSDT | 9% | 8% | 33% | 0% |  |
| DOTUSDT | 9% | 9% | 33% | 0% |  |
| NEARUSDT | 9% | 10% | 22% | 0% |  |
| FILUSDT | 9% | 7% | 30% | 0% |  |
| BNBUSDT | 9% | 9% | 34% | 0% |  |
| BTCUSDT | 9% | 8% | 31% | 0% |  |
| SEIUSDT | 9% | 6% | 35% | 0% |  |
| OPUSDT | 9% | 7% | 34% | 0% |  |
| WIFUSDT | 8% | 8% | 31% | 0% |  |
| 1000PEPEUSDT | 8% | 7% | 33% | 0% |  |
| SUIUSDT | 8% | 7% | 35% | 0% |  |
| TIAUSDT | 8% | 7% | 34% | 0% |  |
| ARBUSDT | 8% | 7% | 33% | 0% |  |
| ATOMUSDT | 8% | 7% | 33% | 0% |  |
| SOLUSDT | 8% | 7% | 38% | 0% | TURN↑ |
| XLMUSDT | 8% | 7% | 35% | 0% |  |
| DOGEUSDT | 8% | 7% | 29% | 0% |  |
| LINKUSDT | 8% | 8% | 34% | 0% |  |
| APTUSDT | 8% | 7% | 33% | 0% |  |
| AAVEUSDT | 8% | 6% | 36% | 0% |  |
| AVAXUSDT | 7% | 8% | 34% | 0% |  |
| HBARUSDT | 7% | 7% | 32% | 0% |  |
