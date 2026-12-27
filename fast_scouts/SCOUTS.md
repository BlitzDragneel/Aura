# Fast scouts (15-minute candles, 4-hour horizon) — forward record

Updated 2026-12-27 23:01 UTC. Predictions so far: 6851; scored (horizon passed): 6701. Current models trained to 2026-11-03; historical rows may use earlier models. Every prediction is written before its outcome is known. Information only: no bot trades these.


Prospective paper markouts: prospective_fastup_summary.json (separate hashed model cohorts; no real fills).
| Scout | forward AUC | flagged calls | hit rate when flagged | base rate | paper P&L of flags after costs |
|---|---|---|---|---|---|
| UpScout | 0.609 | 82 | 46.3% | 11.0% | +73 bp/trade |
| DownScout | 0.672 | 87 | 33.3% | 15.5% | -55 bp/trade |

Skill is real only if forward AUC stays above 0.55 and flagged hit rates stay above the base rate over hundreds of scored calls (history: UpScout AUC 0.61, DownScout 0.57 in 2025–26).

## What it said, and what came

| Scout | it said | it came | scored |
|---|---|---|---|
| UpScout | up to 10% | 8.0% | 3306 |
| UpScout | 10% to 20% | 12.6% | 3130 |
| UpScout | 20% to 30% | 28.3% | 251 |
| DownScout | up to 10% | 9.7% | 3207 |
| DownScout | 10% to 20% | 18.4% | 2995 |
| DownScout | 20% to 30% | 36.8% | 470 |

## Latest call (2026-12-27T22:45 UTC)

| coin | says up move 4h | says down move 4h | says trend turns up | says trend turns down | flags |
|---|---|---|---|---|---|
| XRPUSDT | 39% | 24% | 41% | 0% | UP TURN↑ |
| ARBUSDT | 39% | 26% | 49% | 0% | UP DOWN TURN↑ |
| ETHUSDT | 38% | 25% | 41% | 0% | UP TURN↑ |
| ATOMUSDT | 37% | 28% | 46% | 0% | UP DOWN TURN↑ |
| BNBUSDT | 37% | 24% | 40% | 0% | UP TURN↑ |
| BCHUSDT | 36% | 25% | 41% | 0% | UP TURN↑ |
| AAVEUSDT | 36% | 23% | 39% | 0% | UP TURN↑ |
| FILUSDT | 36% | 27% | 48% | 0% | UP DOWN TURN↑ |
| XLMUSDT | 36% | 26% | 44% | 0% | UP DOWN TURN↑ |
| BTCUSDT | 36% | 21% | 42% | 0% | UP TURN↑ |
| SEIUSDT | 35% | 26% | 44% | 0% | UP DOWN TURN↑ |
| SOLUSDT | 35% | 27% | 39% | 0% | UP DOWN TURN↑ |
| LINKUSDT | 34% | 27% | 44% | 0% | UP DOWN TURN↑ |
| ETCUSDT | 33% | 28% | 43% | 0% | UP DOWN TURN↑ |
| APTUSDT | 33% | 25% | 44% | 0% | UP TURN↑ |
| DOGEUSDT | 33% | 27% | 41% | 0% | UP DOWN TURN↑ |
| TRXUSDT | 32% | 24% | 38% | 0% | UP TURN↑ |
| ADAUSDT | 31% | 25% | 43% | 0% | UP TURN↑ |
| LTCUSDT | 31% | 27% | 41% | 0% | UP DOWN TURN↑ |
| AVAXUSDT | 31% | 25% | 38% | 0% | UP TURN↑ |
| HBARUSDT | 31% | 24% | 40% | 0% | UP TURN↑ |
| SUIUSDT | 30% | 26% | 41% | 0% | UP DOWN TURN↑ |
| OPUSDT | 30% | 24% | 42% | 0% | UP TURN↑ |
| 1000PEPEUSDT | 29% | 24% | 41% | 0% | UP TURN↑ |
| TIAUSDT | 29% | 25% | 43% | 0% | UP TURN↑ |
| DOTUSDT | 29% | 25% | 41% | 0% | UP TURN↑ |
| WIFUSDT | 28% | 23% | 39% | 0% | UP TURN↑ |
| INJUSDT | 28% | 24% | 40% | 0% | UP TURN↑ |
| UNIUSDT | 27% | 19% | 37% | 0% | UP TURN↑ |
| NEARUSDT | 21% | 25% | 36% | 0% |  |
