# Fast scouts (15-minute candles, 4-hour horizon) — forward record

Updated 2026-12-27 22:01 UTC. Predictions so far: 6821; scored (horizon passed): 6671. Current models trained to 2026-11-03; historical rows may use earlier models. Every prediction is written before its outcome is known. Information only: no bot trades these.


Prospective paper markouts: prospective_fastup_summary.json (separate hashed model cohorts; no real fills).
| Scout | forward AUC | flagged calls | hit rate when flagged | base rate | paper P&L of flags after costs |
|---|---|---|---|---|---|
| UpScout | 0.611 | 82 | 46.3% | 11.0% | +73 bp/trade |
| DownScout | 0.667 | 87 | 33.3% | 15.2% | -55 bp/trade |

Skill is real only if forward AUC stays above 0.55 and flagged hit rates stay above the base rate over hundreds of scored calls (history: UpScout AUC 0.61, DownScout 0.57 in 2025–26).

## What it said, and what came

| Scout | it said | it came | scored |
|---|---|---|---|
| UpScout | up to 10% | 8.0% | 3306 |
| UpScout | 10% to 20% | 12.7% | 3101 |
| UpScout | 20% to 30% | 28.4% | 250 |
| DownScout | up to 10% | 9.7% | 3207 |
| DownScout | 10% to 20% | 17.8% | 2970 |
| DownScout | 20% to 30% | 36.6% | 465 |

## Latest call (2026-12-27T21:45 UTC)

| coin | says up move 4h | says down move 4h | says trend turns up | says trend turns down | flags |
|---|---|---|---|---|---|
| ETHUSDT | 34% | 24% | 38% | 0% | UP TURN↑ |
| XRPUSDT | 34% | 23% | 38% | 0% | UP TURN↑ |
| BTCUSDT | 34% | 21% | 40% | 0% | UP TURN↑ |
| BCHUSDT | 34% | 24% | 37% | 0% | UP TURN↑ |
| ARBUSDT | 33% | 26% | 44% | 0% | UP DOWN TURN↑ |
| BNBUSDT | 33% | 23% | 38% | 0% | UP TURN↑ |
| AAVEUSDT | 32% | 24% | 36% | 0% | UP |
| HBARUSDT | 32% | 23% | 37% | 0% | UP |
| LINKUSDT | 31% | 26% | 38% | 0% | UP DOWN TURN↑ |
| SEIUSDT | 30% | 25% | 39% | 0% | UP TURN↑ |
| ATOMUSDT | 30% | 26% | 41% | 0% | UP DOWN TURN↑ |
| SOLUSDT | 30% | 25% | 37% | 0% | UP |
| LTCUSDT | 29% | 24% | 37% | 0% | UP TURN↑ |
| ETCUSDT | 29% | 26% | 39% | 0% | UP DOWN TURN↑ |
| ADAUSDT | 28% | 24% | 39% | 0% | UP TURN↑ |
| DOGEUSDT | 28% | 26% | 39% | 0% | UP DOWN TURN↑ |
| 1000PEPEUSDT | 28% | 24% | 38% | 0% | UP TURN↑ |
| AVAXUSDT | 27% | 25% | 35% | 0% | UP |
| XLMUSDT | 27% | 25% | 40% | 0% | UP TURN↑ |
| SUIUSDT | 27% | 25% | 38% | 0% | UP TURN↑ |
| APTUSDT | 27% | 26% | 37% | 0% | UP DOWN TURN↑ |
| FILUSDT | 26% | 24% | 38% | 0% | UP TURN↑ |
| DOTUSDT | 26% | 26% | 37% | 0% | UP DOWN TURN↑ |
| TRXUSDT | 26% | 26% | 35% | 0% | UP DOWN |
| OPUSDT | 25% | 24% | 36% | 0% | UP |
| WIFUSDT | 24% | 23% | 36% | 0% |  |
| TIAUSDT | 23% | 25% | 36% | 0% |  |
| UNIUSDT | 22% | 23% | 32% | 0% |  |
| INJUSDT | 22% | 24% | 32% | 0% |  |
| NEARUSDT | 21% | 24% | 32% | 0% |  |
