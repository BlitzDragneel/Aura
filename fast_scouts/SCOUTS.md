# Fast scouts (15-minute candles, 4-hour horizon) — forward record

Updated 2026-12-29 18:01 UTC. Predictions so far: 8321; scored (horizon passed): 8141. Current models trained to 2026-11-03; historical rows may use earlier models. Every prediction is written before its outcome is known. Information only: no bot trades these.


Prospective paper markouts: prospective_fastup_summary.json (separate hashed model cohorts; no real fills).
| Scout | forward AUC | flagged calls | hit rate when flagged | base rate | paper P&L of flags after costs |
|---|---|---|---|---|---|
| UpScout | 0.572 | 208 | 19.7% | 10.6% | -38 bp/trade |
| DownScout | 0.664 | 117 | 42.7% | 16.8% | -15 bp/trade |

Skill is real only if forward AUC stays above 0.55 and flagged hit rates stay above the base rate over hundreds of scored calls (history: UpScout AUC 0.61, DownScout 0.57 in 2025–26).

## What it said, and what came

| Scout | it said | it came | scored |
|---|---|---|---|
| UpScout | up to 10% | 8.0% | 3430 |
| UpScout | 10% to 20% | 11.9% | 4209 |
| UpScout | 20% to 30% | 18.9% | 433 |
| DownScout | up to 10% | 10.3% | 3285 |
| DownScout | 10% to 20% | 18.2% | 4136 |
| DownScout | 20% to 30% | 39.7% | 690 |

## Latest call (2026-12-29T17:45 UTC)

| coin | says up move 4h | says down move 4h | says trend turns up | says trend turns down | flags |
|---|---|---|---|---|---|
| WIFUSDT | 19% | 16% | 0% | 27% |  |
| XRPUSDT | 18% | 13% | 35% | 0% |  |
| ETCUSDT | 18% | 15% | 32% | 0% |  |
| ATOMUSDT | 18% | 15% | 33% | 0% |  |
| SOLUSDT | 18% | 15% | 33% | 0% |  |
| NEARUSDT | 18% | 15% | 0% | 29% |  |
| TRXUSDT | 17% | 11% | 0% | 24% |  |
| AAVEUSDT | 17% | 14% | 31% | 0% |  |
| ADAUSDT | 17% | 14% | 30% | 0% |  |
| ETHUSDT | 17% | 13% | 32% | 0% |  |
| SUIUSDT | 16% | 14% | 30% | 0% |  |
| INJUSDT | 16% | 14% | 32% | 0% |  |
| BCHUSDT | 16% | 13% | 32% | 0% |  |
| LINKUSDT | 16% | 12% | 31% | 0% |  |
| SEIUSDT | 16% | 13% | 32% | 0% |  |
| OPUSDT | 15% | 12% | 31% | 0% |  |
| FILUSDT | 15% | 11% | 34% | 0% |  |
| TIAUSDT | 15% | 12% | 0% | 25% |  |
| AVAXUSDT | 15% | 12% | 32% | 0% |  |
| LTCUSDT | 15% | 13% | 0% | 25% |  |
| BNBUSDT | 14% | 13% | 31% | 0% |  |
| DOGEUSDT | 14% | 13% | 30% | 0% |  |
| HBARUSDT | 14% | 12% | 30% | 0% |  |
| DOTUSDT | 14% | 12% | 0% | 24% |  |
| XLMUSDT | 14% | 12% | 0% | 25% |  |
| BTCUSDT | 13% | 12% | 30% | 0% |  |
| APTUSDT | 13% | 12% | 29% | 0% |  |
| 1000PEPEUSDT | 13% | 12% | 30% | 0% |  |
| UNIUSDT | 13% | 12% | 29% | 0% |  |
| ARBUSDT | 12% | 12% | 29% | 0% |  |
