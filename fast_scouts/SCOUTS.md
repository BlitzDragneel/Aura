# Fast scouts (15-minute candles, 4-hour horizon) — forward record

Updated 2026-12-27 21:08 UTC. Predictions so far: 6791; scored (horizon passed): 6641. Current models trained to 2026-11-03; historical rows may use earlier models. Every prediction is written before its outcome is known. Information only: no bot trades these.


Prospective paper markouts: prospective_fastup_summary.json (separate hashed model cohorts; no real fills).
| Scout | forward AUC | flagged calls | hit rate when flagged | base rate | paper P&L of flags after costs |
|---|---|---|---|---|---|
| UpScout | 0.612 | 82 | 46.3% | 11.1% | +73 bp/trade |
| DownScout | 0.661 | 87 | 33.3% | 14.9% | -55 bp/trade |

Skill is real only if forward AUC stays above 0.55 and flagged hit rates stay above the base rate over hundreds of scored calls (history: UpScout AUC 0.61, DownScout 0.57 in 2025–26).

## What it said, and what came

| Scout | it said | it came | scored |
|---|---|---|---|
| UpScout | up to 10% | 8.0% | 3306 |
| UpScout | 10% to 20% | 12.8% | 3071 |
| UpScout | 20% to 30% | 28.4% | 250 |
| DownScout | up to 10% | 9.7% | 3207 |
| DownScout | 10% to 20% | 17.4% | 2951 |
| DownScout | 20% to 30% | 35.5% | 454 |

## Latest call (2026-12-27T20:45 UTC)

| coin | says up move 4h | says down move 4h | says trend turns up | says trend turns down | flags |
|---|---|---|---|---|---|
| BTCUSDT | 30% | 22% | 0% | 28% | UP |
| ETHUSDT | 29% | 23% | 0% | 29% | UP |
| XRPUSDT | 29% | 24% | 0% | 28% | UP |
| ARBUSDT | 28% | 24% | 0% | 27% | UP |
| AAVEUSDT | 28% | 22% | 0% | 26% | UP |
| SOLUSDT | 28% | 22% | 0% | 28% | UP |
| BCHUSDT | 28% | 22% | 36% | 0% | UP |
| XLMUSDT | 28% | 25% | 0% | 26% | UP DOWN |
| TRXUSDT | 27% | 22% | 36% | 0% | UP |
| BNBUSDT | 27% | 25% | 0% | 28% | UP |
| LINKUSDT | 26% | 23% | 0% | 30% | UP |
| LTCUSDT | 25% | 22% | 37% | 0% | UP TURN↑ |
| SEIUSDT | 25% | 26% | 38% | 0% | UP DOWN TURN↑ |
| DOTUSDT | 24% | 25% | 0% | 33% | UP |
| FILUSDT | 24% | 22% | 36% | 0% |  |
| HBARUSDT | 24% | 21% | 0% | 28% |  |
| ADAUSDT | 24% | 23% | 36% | 0% |  |
| OPUSDT | 24% | 23% | 0% | 25% |  |
| ETCUSDT | 24% | 26% | 0% | 31% | DOWN |
| DOGEUSDT | 24% | 24% | 0% | 32% |  |
| ATOMUSDT | 24% | 27% | 0% | 28% | DOWN |
| SUIUSDT | 23% | 24% | 36% | 0% |  |
| AVAXUSDT | 22% | 24% | 0% | 35% |  |
| 1000PEPEUSDT | 22% | 24% | 0% | 29% |  |
| APTUSDT | 22% | 25% | 0% | 34% |  |
| TIAUSDT | 21% | 23% | 33% | 0% |  |
| UNIUSDT | 20% | 19% | 0% | 32% |  |
| WIFUSDT | 20% | 20% | 35% | 0% |  |
| NEARUSDT | 19% | 24% | 0% | 34% |  |
| INJUSDT | 19% | 21% | 31% | 0% |  |
