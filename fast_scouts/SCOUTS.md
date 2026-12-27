# Fast scouts (15-minute candles, 4-hour horizon) — forward record

Updated 2026-12-27 20:57 UTC. Predictions so far: 6761; scored (horizon passed): 6611. Current models trained to 2026-11-03; historical rows may use earlier models. Every prediction is written before its outcome is known. Information only: no bot trades these.


Prospective paper markouts: prospective_fastup_summary.json (separate hashed model cohorts; no real fills).
| Scout | forward AUC | flagged calls | hit rate when flagged | base rate | paper P&L of flags after costs |
|---|---|---|---|---|---|
| UpScout | 0.613 | 82 | 46.3% | 11.1% | +73 bp/trade |
| DownScout | 0.662 | 87 | 33.3% | 14.9% | -55 bp/trade |

Skill is real only if forward AUC stays above 0.55 and flagged hit rates stay above the base rate over hundreds of scored calls (history: UpScout AUC 0.61, DownScout 0.57 in 2025–26).

## What it said, and what came

| Scout | it said | it came | scored |
|---|---|---|---|
| UpScout | up to 10% | 8.0% | 3306 |
| UpScout | 10% to 20% | 12.9% | 3041 |
| UpScout | 20% to 30% | 28.4% | 250 |
| DownScout | up to 10% | 9.7% | 3207 |
| DownScout | 10% to 20% | 17.5% | 2921 |
| DownScout | 20% to 30% | 35.5% | 454 |

## Latest call (2026-12-27T20:30 UTC)

| coin | says up move 4h | says down move 4h | says trend turns up | says trend turns down | flags |
|---|---|---|---|---|---|
| BCHUSDT | 28% | 21% | 0% | 25% | UP |
| XRPUSDT | 26% | 21% | 0% | 34% | UP |
| SOLUSDT | 26% | 20% | 0% | 33% | UP |
| LINKUSDT | 26% | 23% | 0% | 35% | UP |
| ETHUSDT | 26% | 19% | 0% | 33% | UP |
| BTCUSDT | 25% | 19% | 0% | 34% | UP |
| AAVEUSDT | 25% | 20% | 0% | 33% | UP |
| XLMUSDT | 25% | 25% | 0% | 30% | UP |
| TRXUSDT | 24% | 21% | 34% | 0% |  |
| ADAUSDT | 23% | 21% | 0% | 35% |  |
| HBARUSDT | 23% | 20% | 0% | 32% |  |
| ARBUSDT | 23% | 20% | 0% | 36% |  |
| BNBUSDT | 23% | 21% | 0% | 34% |  |
| DOGEUSDT | 23% | 21% | 0% | 35% |  |
| LTCUSDT | 22% | 19% | 37% | 0% |  |
| ETCUSDT | 21% | 24% | 0% | 36% |  |
| SEIUSDT | 21% | 23% | 0% | 32% |  |
| SUIUSDT | 21% | 22% | 0% | 30% |  |
| 1000PEPEUSDT | 21% | 20% | 0% | 36% |  |
| FILUSDT | 20% | 20% | 36% | 0% |  |
| DOTUSDT | 20% | 23% | 0% | 34% |  |
| WIFUSDT | 20% | 18% | 37% | 0% | TURN↑ |
| ATOMUSDT | 20% | 24% | 0% | 33% |  |
| AVAXUSDT | 20% | 23% | 0% | 36% |  |
| NEARUSDT | 19% | 23% | 0% | 35% |  |
| OPUSDT | 19% | 21% | 0% | 32% |  |
| APTUSDT | 18% | 23% | 0% | 34% |  |
| TIAUSDT | 18% | 21% | 0% | 29% |  |
| UNIUSDT | 17% | 18% | 0% | 32% |  |
| INJUSDT | 17% | 21% | 0% | 30% |  |
