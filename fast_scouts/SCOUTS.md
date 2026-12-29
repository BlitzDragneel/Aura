# Fast scouts (15-minute candles, 4-hour horizon) — forward record

Updated 2026-12-29 23:25 UTC. Predictions so far: 8501; scored (horizon passed): 8321. Current models trained to 2026-11-03; historical rows may use earlier models. Every prediction is written before its outcome is known. Information only: no bot trades these.


Prospective paper markouts: prospective_fastup_summary.json (separate hashed model cohorts; no real fills).
| Scout | forward AUC | flagged calls | hit rate when flagged | base rate | paper P&L of flags after costs |
|---|---|---|---|---|---|
| UpScout | 0.569 | 208 | 19.7% | 10.5% | -38 bp/trade |
| DownScout | 0.662 | 117 | 42.7% | 16.8% | -15 bp/trade |

Skill is real only if forward AUC stays above 0.55 and flagged hit rates stay above the base rate over hundreds of scored calls (history: UpScout AUC 0.61, DownScout 0.57 in 2025–26).

## What it said, and what came

| Scout | it said | it came | scored |
|---|---|---|---|
| UpScout | up to 10% | 8.0% | 3430 |
| UpScout | 10% to 20% | 11.5% | 4387 |
| UpScout | 20% to 30% | 19.1% | 435 |
| DownScout | up to 10% | 10.3% | 3289 |
| DownScout | 10% to 20% | 18.1% | 4311 |
| DownScout | 20% to 30% | 39.8% | 691 |

## Latest call (2026-12-29T23:00 UTC)

| coin | says up move 4h | says down move 4h | says trend turns up | says trend turns down | flags |
|---|---|---|---|---|---|
| WIFUSDT | 24% | 21% | 0% | 32% |  |
| SEIUSDT | 16% | 15% | 0% | 26% |  |
| TRXUSDT | 15% | 12% | 33% | 0% |  |
| NEARUSDT | 15% | 15% | 0% | 28% |  |
| AVAXUSDT | 14% | 13% | 0% | 27% |  |
| FILUSDT | 14% | 11% | 0% | 25% |  |
| SOLUSDT | 13% | 12% | 0% | 25% |  |
| TIAUSDT | 13% | 11% | 0% | 25% |  |
| DOTUSDT | 13% | 11% | 0% | 24% |  |
| 1000PEPEUSDT | 12% | 12% | 0% | 25% |  |
| XRPUSDT | 12% | 12% | 0% | 24% |  |
| LTCUSDT | 12% | 12% | 0% | 27% |  |
| ATOMUSDT | 12% | 12% | 0% | 24% |  |
| ADAUSDT | 12% | 13% | 0% | 26% |  |
| XLMUSDT | 12% | 12% | 0% | 24% |  |
| APTUSDT | 12% | 12% | 0% | 24% |  |
| SUIUSDT | 11% | 12% | 0% | 25% |  |
| BNBUSDT | 11% | 12% | 0% | 24% |  |
| HBARUSDT | 11% | 13% | 0% | 28% |  |
| INJUSDT | 11% | 12% | 0% | 25% |  |
| AAVEUSDT | 10% | 12% | 26% | 0% |  |
| OPUSDT | 10% | 11% | 0% | 23% |  |
| ETCUSDT | 10% | 12% | 0% | 25% |  |
| BTCUSDT | 9% | 11% | 0% | 24% |  |
| ETHUSDT | 9% | 11% | 0% | 24% |  |
| DOGEUSDT | 9% | 11% | 0% | 24% |  |
| BCHUSDT | 9% | 10% | 0% | 24% |  |
| ARBUSDT | 8% | 11% | 0% | 24% |  |
| UNIUSDT | 8% | 10% | 0% | 24% |  |
| LINKUSDT | 8% | 11% | 0% | 25% |  |
