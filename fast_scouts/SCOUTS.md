# Fast scouts (15-minute candles, 4-hour horizon) — forward record

Updated 2026-12-28 11:01 UTC. Predictions so far: 7271; scored (horizon passed): 7091. Current models trained to 2026-11-03; historical rows may use earlier models. Every prediction is written before its outcome is known. Information only: no bot trades these.


Prospective paper markouts: prospective_fastup_summary.json (separate hashed model cohorts; no real fills).
| Scout | forward AUC | flagged calls | hit rate when flagged | base rate | paper P&L of flags after costs |
|---|---|---|---|---|---|
| UpScout | 0.582 | 187 | 20.3% | 10.4% | -46 bp/trade |
| DownScout | 0.700 | 113 | 44.2% | 18.1% | -15 bp/trade |

Skill is real only if forward AUC stays above 0.55 and flagged hit rates stay above the base rate over hundreds of scored calls (history: UpScout AUC 0.61, DownScout 0.57 in 2025–26).

## What it said, and what came

| Scout | it said | it came | scored |
|---|---|---|---|
| UpScout | up to 10% | 8.0% | 3306 |
| UpScout | 10% to 20% | 11.7% | 3359 |
| UpScout | 20% to 30% | 19.9% | 357 |
| DownScout | up to 10% | 9.7% | 3208 |
| DownScout | 10% to 20% | 21.5% | 3240 |
| DownScout | 20% to 30% | 44.0% | 614 |

## Latest call (2026-12-28T10:45 UTC)

| coin | says up move 4h | says down move 4h | says trend turns up | says trend turns down | flags |
|---|---|---|---|---|---|
| TRXUSDT | 24% | 20% | 36% | 0% |  |
| 1000PEPEUSDT | 21% | 19% | 32% | 0% |  |
| LTCUSDT | 19% | 17% | 35% | 0% |  |
| ATOMUSDT | 18% | 19% | 0% | 29% |  |
| BCHUSDT | 18% | 16% | 0% | 31% |  |
| XLMUSDT | 18% | 19% | 34% | 0% |  |
| ARBUSDT | 16% | 15% | 31% | 0% |  |
| WIFUSDT | 16% | 17% | 31% | 0% |  |
| HBARUSDT | 16% | 16% | 32% | 0% |  |
| ADAUSDT | 16% | 16% | 0% | 29% |  |
| OPUSDT | 16% | 16% | 30% | 0% |  |
| BNBUSDT | 16% | 17% | 0% | 29% |  |
| AVAXUSDT | 15% | 17% | 0% | 28% |  |
| ETCUSDT | 15% | 16% | 32% | 0% |  |
| SEIUSDT | 15% | 16% | 0% | 28% |  |
| DOTUSDT | 15% | 17% | 30% | 0% |  |
| APTUSDT | 15% | 15% | 29% | 0% |  |
| TIAUSDT | 15% | 15% | 29% | 0% |  |
| LINKUSDT | 15% | 16% | 31% | 0% |  |
| SUIUSDT | 15% | 16% | 32% | 0% |  |
| SOLUSDT | 14% | 16% | 0% | 29% |  |
| DOGEUSDT | 14% | 16% | 32% | 0% |  |
| AAVEUSDT | 14% | 15% | 29% | 0% |  |
| XRPUSDT | 14% | 16% | 32% | 0% |  |
| BTCUSDT | 14% | 16% | 0% | 32% |  |
| NEARUSDT | 13% | 14% | 29% | 0% |  |
| FILUSDT | 13% | 15% | 28% | 0% |  |
| INJUSDT | 13% | 15% | 29% | 0% |  |
| UNIUSDT | 13% | 13% | 25% | 0% |  |
| ETHUSDT | 13% | 15% | 29% | 0% |  |
