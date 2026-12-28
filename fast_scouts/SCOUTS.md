# Fast scouts (15-minute candles, 4-hour horizon) — forward record

Updated 2026-12-28 10:01 UTC. Predictions so far: 7241; scored (horizon passed): 7061. Current models trained to 2026-11-03; historical rows may use earlier models. Every prediction is written before its outcome is known. Information only: no bot trades these.


Prospective paper markouts: prospective_fastup_summary.json (separate hashed model cohorts; no real fills).
| Scout | forward AUC | flagged calls | hit rate when flagged | base rate | paper P&L of flags after costs |
|---|---|---|---|---|---|
| UpScout | 0.584 | 187 | 20.3% | 10.4% | -46 bp/trade |
| DownScout | 0.700 | 113 | 44.2% | 17.9% | -15 bp/trade |

Skill is real only if forward AUC stays above 0.55 and flagged hit rates stay above the base rate over hundreds of scored calls (history: UpScout AUC 0.61, DownScout 0.57 in 2025–26).

## What it said, and what came

| Scout | it said | it came | scored |
|---|---|---|---|
| UpScout | up to 10% | 8.0% | 3306 |
| UpScout | 10% to 20% | 11.8% | 3330 |
| UpScout | 20% to 30% | 19.9% | 356 |
| DownScout | up to 10% | 9.7% | 3208 |
| DownScout | 10% to 20% | 21.2% | 3210 |
| DownScout | 20% to 30% | 44.0% | 614 |

## Latest call (2026-12-28T09:45 UTC)

| coin | says up move 4h | says down move 4h | says trend turns up | says trend turns down | flags |
|---|---|---|---|---|---|
| TRXUSDT | 21% | 17% | 35% | 0% |  |
| ARBUSDT | 19% | 16% | 31% | 0% |  |
| ATOMUSDT | 18% | 17% | 31% | 0% |  |
| XRPUSDT | 17% | 15% | 31% | 0% |  |
| ADAUSDT | 17% | 14% | 32% | 0% |  |
| OPUSDT | 17% | 16% | 29% | 0% |  |
| XLMUSDT | 16% | 16% | 32% | 0% |  |
| BCHUSDT | 16% | 15% | 29% | 0% |  |
| BNBUSDT | 16% | 15% | 31% | 0% |  |
| 1000PEPEUSDT | 16% | 14% | 30% | 0% |  |
| SEIUSDT | 16% | 15% | 30% | 0% |  |
| APTUSDT | 16% | 14% | 30% | 0% |  |
| DOGEUSDT | 16% | 14% | 32% | 0% |  |
| HBARUSDT | 16% | 15% | 31% | 0% |  |
| AVAXUSDT | 16% | 15% | 32% | 0% |  |
| DOTUSDT | 16% | 15% | 30% | 0% |  |
| ETCUSDT | 16% | 15% | 31% | 0% |  |
| SOLUSDT | 16% | 15% | 30% | 0% |  |
| BTCUSDT | 15% | 15% | 33% | 0% |  |
| FILUSDT | 15% | 14% | 30% | 0% |  |
| LINKUSDT | 15% | 15% | 31% | 0% |  |
| LTCUSDT | 15% | 14% | 30% | 0% |  |
| WIFUSDT | 15% | 15% | 30% | 0% |  |
| ETHUSDT | 15% | 14% | 29% | 0% |  |
| SUIUSDT | 15% | 14% | 31% | 0% |  |
| AAVEUSDT | 15% | 15% | 27% | 0% |  |
| INJUSDT | 14% | 14% | 30% | 0% |  |
| NEARUSDT | 14% | 12% | 28% | 0% |  |
| TIAUSDT | 14% | 13% | 28% | 0% |  |
| UNIUSDT | 12% | 12% | 25% | 0% |  |
