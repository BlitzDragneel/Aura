# Fast scouts (15-minute candles, 4-hour horizon) — forward record

Updated 2026-12-28 00:01 UTC. Predictions so far: 6881; scored (horizon passed): 6731. Current models trained to 2026-11-03; historical rows may use earlier models. Every prediction is written before its outcome is known. Information only: no bot trades these.


Prospective paper markouts: prospective_fastup_summary.json (separate hashed model cohorts; no real fills).
| Scout | forward AUC | flagged calls | hit rate when flagged | base rate | paper P&L of flags after costs |
|---|---|---|---|---|---|
| UpScout | 0.608 | 82 | 46.3% | 10.9% | +73 bp/trade |
| DownScout | 0.678 | 87 | 33.3% | 15.9% | -55 bp/trade |

Skill is real only if forward AUC stays above 0.55 and flagged hit rates stay above the base rate over hundreds of scored calls (history: UpScout AUC 0.61, DownScout 0.57 in 2025–26).

## What it said, and what came

| Scout | it said | it came | scored |
|---|---|---|---|
| UpScout | up to 10% | 8.0% | 3306 |
| UpScout | 10% to 20% | 12.4% | 3160 |
| UpScout | 20% to 30% | 28.3% | 251 |
| DownScout | up to 10% | 9.7% | 3207 |
| DownScout | 10% to 20% | 19.2% | 3024 |
| DownScout | 20% to 30% | 36.9% | 471 |

## Latest call (2026-12-27T23:45 UTC)

| coin | says up move 4h | says down move 4h | says trend turns up | says trend turns down | flags |
|---|---|---|---|---|---|
| ATOMUSDT | 40% | 26% | 47% | 0% | UP DOWN TURN↑ |
| ADAUSDT | 40% | 25% | 46% | 0% | UP TURN↑ |
| SEIUSDT | 39% | 25% | 47% | 0% | UP TURN↑ |
| ARBUSDT | 38% | 25% | 48% | 0% | UP TURN↑ |
| OPUSDT | 37% | 24% | 47% | 0% | UP TURN↑ |
| XLMUSDT | 37% | 26% | 47% | 0% | UP DOWN TURN↑ |
| DOGEUSDT | 36% | 25% | 44% | 0% | UP TURN↑ |
| APTUSDT | 35% | 25% | 43% | 0% | UP TURN↑ |
| XRPUSDT | 34% | 25% | 46% | 0% | UP TURN↑ |
| FILUSDT | 34% | 24% | 46% | 0% | UP TURN↑ |
| BTCUSDT | 34% | 23% | 41% | 0% | UP TURN↑ |
| INJUSDT | 34% | 23% | 43% | 0% | UP TURN↑ |
| AVAXUSDT | 34% | 25% | 40% | 0% | UP TURN↑ |
| ETHUSDT | 34% | 24% | 41% | 0% | UP TURN↑ |
| ETCUSDT | 33% | 25% | 43% | 0% | UP TURN↑ |
| BNBUSDT | 33% | 25% | 42% | 0% | UP TURN↑ |
| BCHUSDT | 32% | 24% | 39% | 0% | UP TURN↑ |
| TIAUSDT | 32% | 23% | 44% | 0% | UP TURN↑ |
| SUIUSDT | 32% | 25% | 42% | 0% | UP TURN↑ |
| LINKUSDT | 32% | 24% | 45% | 0% | UP TURN↑ |
| SOLUSDT | 32% | 26% | 43% | 0% | UP DOWN TURN↑ |
| DOTUSDT | 32% | 23% | 42% | 0% | UP TURN↑ |
| AAVEUSDT | 31% | 23% | 39% | 0% | UP TURN↑ |
| WIFUSDT | 30% | 24% | 42% | 0% | UP TURN↑ |
| 1000PEPEUSDT | 30% | 23% | 43% | 0% | UP TURN↑ |
| LTCUSDT | 30% | 25% | 41% | 0% | UP TURN↑ |
| TRXUSDT | 29% | 23% | 33% | 0% | UP |
| HBARUSDT | 28% | 24% | 40% | 0% | UP TURN↑ |
| NEARUSDT | 24% | 23% | 38% | 0% | TURN↑ |
| UNIUSDT | 23% | 21% | 36% | 0% |  |
