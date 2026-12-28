# Fast scouts (15-minute candles, 4-hour horizon) — forward record

Updated 2026-12-28 03:01 UTC. Predictions so far: 7001; scored (horizon passed): 6851. Current models trained to 2026-11-03; historical rows may use earlier models. Every prediction is written before its outcome is known. Information only: no bot trades these.


Prospective paper markouts: prospective_fastup_summary.json (separate hashed model cohorts; no real fills).
| Scout | forward AUC | flagged calls | hit rate when flagged | base rate | paper P&L of flags after costs |
|---|---|---|---|---|---|
| UpScout | 0.597 | 158 | 24.1% | 10.7% | -37 bp/trade |
| DownScout | 0.699 | 110 | 44.5% | 16.9% | -17 bp/trade |

Skill is real only if forward AUC stays above 0.55 and flagged hit rates stay above the base rate over hundreds of scored calls (history: UpScout AUC 0.61, DownScout 0.57 in 2025–26).

## What it said, and what came

| Scout | it said | it came | scored |
|---|---|---|---|
| UpScout | up to 10% | 8.0% | 3306 |
| UpScout | 10% to 20% | 12.4% | 3171 |
| UpScout | 20% to 30% | 21.6% | 329 |
| DownScout | up to 10% | 9.7% | 3207 |
| DownScout | 10% to 20% | 19.3% | 3034 |
| DownScout | 20% to 30% | 44.8% | 581 |

## Latest call (2026-12-28T02:45 UTC)

| coin | says up move 4h | says down move 4h | says trend turns up | says trend turns down | flags |
|---|---|---|---|---|---|
| XLMUSDT | 20% | 18% | 37% | 0% | TURN↑ |
| TRXUSDT | 18% | 15% | 33% | 0% |  |
| SEIUSDT | 18% | 18% | 34% | 0% |  |
| AVAXUSDT | 18% | 19% | 33% | 0% |  |
| ATOMUSDT | 17% | 18% | 33% | 0% |  |
| TIAUSDT | 17% | 14% | 33% | 0% |  |
| XRPUSDT | 17% | 18% | 35% | 0% |  |
| BCHUSDT | 17% | 17% | 32% | 0% |  |
| OPUSDT | 17% | 16% | 33% | 0% |  |
| SUIUSDT | 17% | 16% | 32% | 0% |  |
| SOLUSDT | 16% | 17% | 32% | 0% |  |
| ARBUSDT | 16% | 18% | 33% | 0% |  |
| ETCUSDT | 16% | 17% | 32% | 0% |  |
| AAVEUSDT | 16% | 15% | 32% | 0% |  |
| DOGEUSDT | 16% | 17% | 34% | 0% |  |
| 1000PEPEUSDT | 16% | 14% | 31% | 0% |  |
| BTCUSDT | 16% | 19% | 32% | 0% |  |
| BNBUSDT | 16% | 19% | 32% | 0% |  |
| HBARUSDT | 16% | 14% | 30% | 0% |  |
| NEARUSDT | 15% | 14% | 32% | 0% |  |
| DOTUSDT | 15% | 16% | 30% | 0% |  |
| ADAUSDT | 15% | 14% | 32% | 0% |  |
| FILUSDT | 15% | 16% | 0% | 23% |  |
| WIFUSDT | 15% | 14% | 30% | 0% |  |
| INJUSDT | 14% | 13% | 30% | 0% |  |
| APTUSDT | 14% | 15% | 30% | 0% |  |
| ETHUSDT | 14% | 17% | 30% | 0% |  |
| UNIUSDT | 14% | 13% | 29% | 0% |  |
| LINKUSDT | 13% | 15% | 30% | 0% |  |
| LTCUSDT | 13% | 13% | 28% | 0% |  |
