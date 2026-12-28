# Fast scouts (15-minute candles, 4-hour horizon) — forward record

Updated 2026-12-28 14:01 UTC. Predictions so far: 7361; scored (horizon passed): 7181. Current models trained to 2026-11-03; historical rows may use earlier models. Every prediction is written before its outcome is known. Information only: no bot trades these.


Prospective paper markouts: prospective_fastup_summary.json (separate hashed model cohorts; no real fills).
| Scout | forward AUC | flagged calls | hit rate when flagged | base rate | paper P&L of flags after costs |
|---|---|---|---|---|---|
| UpScout | 0.581 | 205 | 20.0% | 10.4% | -39 bp/trade |
| DownScout | 0.697 | 113 | 44.2% | 17.9% | -15 bp/trade |

Skill is real only if forward AUC stays above 0.55 and flagged hit rates stay above the base rate over hundreds of scored calls (history: UpScout AUC 0.61, DownScout 0.57 in 2025–26).

## What it said, and what came

| Scout | it said | it came | scored |
|---|---|---|---|
| UpScout | up to 10% | 8.0% | 3306 |
| UpScout | 10% to 20% | 11.6% | 3399 |
| UpScout | 20% to 30% | 19.2% | 407 |
| DownScout | up to 10% | 9.7% | 3208 |
| DownScout | 10% to 20% | 21.0% | 3329 |
| DownScout | 20% to 30% | 43.9% | 615 |

## Latest call (2026-12-28T13:45 UTC)

| coin | says up move 4h | says down move 4h | says trend turns up | says trend turns down | flags |
|---|---|---|---|---|---|
| TRXUSDT | 27% | 32% | 38% | 0% | UP DOWN TURN↑ |
| BCHUSDT | 22% | 22% | 0% | 33% |  |
| 1000PEPEUSDT | 20% | 21% | 30% | 0% |  |
| ARBUSDT | 20% | 21% | 30% | 0% |  |
| XRPUSDT | 20% | 24% | 31% | 0% |  |
| XLMUSDT | 19% | 26% | 31% | 0% | DOWN |
| DOTUSDT | 19% | 22% | 0% | 34% |  |
| ATOMUSDT | 19% | 23% | 0% | 34% |  |
| SEIUSDT | 19% | 24% | 30% | 0% |  |
| SUIUSDT | 19% | 23% | 0% | 35% |  |
| LINKUSDT | 19% | 22% | 0% | 36% |  |
| DOGEUSDT | 19% | 22% | 0% | 31% |  |
| WIFUSDT | 18% | 22% | 0% | 36% |  |
| BTCUSDT | 18% | 23% | 0% | 35% |  |
| ETCUSDT | 18% | 22% | 28% | 0% |  |
| ETHUSDT | 18% | 22% | 0% | 35% |  |
| TIAUSDT | 18% | 20% | 0% | 30% |  |
| OPUSDT | 18% | 24% | 29% | 0% |  |
| SOLUSDT | 18% | 23% | 0% | 34% |  |
| INJUSDT | 18% | 21% | 0% | 32% |  |
| ADAUSDT | 18% | 22% | 0% | 29% |  |
| LTCUSDT | 18% | 23% | 30% | 0% |  |
| APTUSDT | 18% | 21% | 0% | 36% |  |
| NEARUSDT | 17% | 21% | 0% | 30% |  |
| FILUSDT | 17% | 21% | 0% | 27% |  |
| BNBUSDT | 17% | 24% | 0% | 35% |  |
| AVAXUSDT | 16% | 22% | 0% | 34% |  |
| AAVEUSDT | 16% | 24% | 0% | 35% |  |
| HBARUSDT | 16% | 22% | 0% | 34% |  |
| UNIUSDT | 16% | 20% | 0% | 33% |  |
