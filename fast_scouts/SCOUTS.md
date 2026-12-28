# Fast scouts (15-minute candles, 4-hour horizon) — forward record

Updated 2026-12-28 09:01 UTC. Predictions so far: 7211; scored (horizon passed): 7031. Current models trained to 2026-11-03; historical rows may use earlier models. Every prediction is written before its outcome is known. Information only: no bot trades these.


Prospective paper markouts: prospective_fastup_summary.json (separate hashed model cohorts; no real fills).
| Scout | forward AUC | flagged calls | hit rate when flagged | base rate | paper P&L of flags after costs |
|---|---|---|---|---|---|
| UpScout | 0.585 | 187 | 20.3% | 10.5% | -46 bp/trade |
| DownScout | 0.701 | 113 | 44.2% | 17.6% | -15 bp/trade |

Skill is real only if forward AUC stays above 0.55 and flagged hit rates stay above the base rate over hundreds of scored calls (history: UpScout AUC 0.61, DownScout 0.57 in 2025–26).

## What it said, and what came

| Scout | it said | it came | scored |
|---|---|---|---|
| UpScout | up to 10% | 8.0% | 3306 |
| UpScout | 10% to 20% | 11.9% | 3301 |
| UpScout | 20% to 30% | 20.0% | 355 |
| DownScout | up to 10% | 9.7% | 3207 |
| DownScout | 10% to 20% | 20.5% | 3181 |
| DownScout | 20% to 30% | 44.0% | 614 |

## Latest call (2026-12-28T08:45 UTC)

| coin | says up move 4h | says down move 4h | says trend turns up | says trend turns down | flags |
|---|---|---|---|---|---|
| TRXUSDT | 23% | 20% | 35% | 0% |  |
| ARBUSDT | 19% | 16% | 32% | 0% |  |
| ATOMUSDT | 19% | 16% | 33% | 0% |  |
| XLMUSDT | 18% | 16% | 33% | 0% |  |
| SEIUSDT | 18% | 16% | 31% | 0% |  |
| DOGEUSDT | 18% | 16% | 33% | 0% |  |
| LTCUSDT | 18% | 16% | 28% | 0% |  |
| XRPUSDT | 18% | 16% | 32% | 0% |  |
| OPUSDT | 18% | 15% | 31% | 0% |  |
| BTCUSDT | 17% | 17% | 29% | 0% |  |
| BNBUSDT | 17% | 18% | 32% | 0% |  |
| AVAXUSDT | 17% | 16% | 32% | 0% |  |
| HBARUSDT | 17% | 15% | 31% | 0% |  |
| DOTUSDT | 17% | 16% | 31% | 0% |  |
| 1000PEPEUSDT | 17% | 15% | 28% | 0% |  |
| BCHUSDT | 17% | 16% | 30% | 0% |  |
| WIFUSDT | 17% | 15% | 30% | 0% |  |
| SOLUSDT | 17% | 16% | 31% | 0% |  |
| ETHUSDT | 17% | 16% | 30% | 0% |  |
| INJUSDT | 17% | 14% | 32% | 0% |  |
| LINKUSDT | 16% | 15% | 31% | 0% |  |
| APTUSDT | 16% | 15% | 30% | 0% |  |
| NEARUSDT | 16% | 15% | 29% | 0% |  |
| SUIUSDT | 16% | 15% | 31% | 0% |  |
| ETCUSDT | 16% | 15% | 32% | 0% |  |
| FILUSDT | 16% | 15% | 30% | 0% |  |
| ADAUSDT | 16% | 15% | 31% | 0% |  |
| TIAUSDT | 15% | 15% | 29% | 0% |  |
| AAVEUSDT | 15% | 15% | 26% | 0% |  |
| UNIUSDT | 15% | 13% | 26% | 0% |  |
