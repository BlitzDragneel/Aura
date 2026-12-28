# Fast scouts (15-minute candles, 4-hour horizon) — forward record

Updated 2026-12-28 00:53 UTC. Predictions so far: 6911; scored (horizon passed): 6731. Current models trained to 2026-11-03; historical rows may use earlier models. Every prediction is written before its outcome is known. Information only: no bot trades these.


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

## Latest call (2026-12-28T00:30 UTC)

| coin | says up move 4h | says down move 4h | says trend turns up | says trend turns down | flags |
|---|---|---|---|---|---|
| ETCUSDT | 24% | 20% | 36% | 0% | UP |
| ARBUSDT | 24% | 21% | 37% | 0% | TURN↑ |
| TRXUSDT | 23% | 18% | 37% | 0% | TURN↑ |
| XLMUSDT | 23% | 20% | 37% | 0% | TURN↑ |
| OPUSDT | 22% | 21% | 35% | 0% |  |
| SEIUSDT | 22% | 18% | 36% | 0% |  |
| DOGEUSDT | 22% | 17% | 36% | 0% |  |
| FILUSDT | 21% | 16% | 33% | 0% |  |
| APTUSDT | 21% | 17% | 33% | 0% |  |
| WIFUSDT | 21% | 18% | 35% | 0% |  |
| ATOMUSDT | 21% | 17% | 35% | 0% |  |
| DOTUSDT | 20% | 15% | 34% | 0% |  |
| INJUSDT | 20% | 16% | 34% | 0% |  |
| HBARUSDT | 20% | 16% | 34% | 0% |  |
| ADAUSDT | 20% | 17% | 35% | 0% |  |
| SUIUSDT | 20% | 18% | 34% | 0% |  |
| AAVEUSDT | 19% | 16% | 33% | 0% |  |
| AVAXUSDT | 19% | 16% | 33% | 0% |  |
| TIAUSDT | 19% | 16% | 33% | 0% |  |
| LINKUSDT | 18% | 18% | 31% | 0% |  |
| XRPUSDT | 18% | 17% | 32% | 0% |  |
| NEARUSDT | 18% | 15% | 33% | 0% |  |
| UNIUSDT | 18% | 16% | 30% | 0% |  |
| ETHUSDT | 17% | 17% | 31% | 0% |  |
| BNBUSDT | 17% | 18% | 32% | 0% |  |
| 1000PEPEUSDT | 17% | 15% | 33% | 0% |  |
| LTCUSDT | 17% | 17% | 32% | 0% |  |
| BTCUSDT | 17% | 17% | 31% | 0% |  |
| BCHUSDT | 17% | 16% | 31% | 0% |  |
| SOLUSDT | 16% | 16% | 32% | 0% |  |
