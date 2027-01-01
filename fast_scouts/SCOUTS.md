# Fast scouts (15-minute candles, 4-hour horizon) — forward record

Updated 2027-01-01 20:01 UTC. Predictions so far: 10811; scored (horizon passed): 10661. Current models trained to 2026-11-03; historical rows may use earlier models. Every prediction is written before its outcome is known. Information only: no bot trades these.


Prospective paper markouts: prospective_fastup_summary.json (separate hashed model cohorts; no real fills).
| Scout | forward AUC | flagged calls | hit rate when flagged | base rate | paper P&L of flags after costs |
|---|---|---|---|---|---|
| UpScout | 0.568 | 215 | 19.5% | 12.0% | -38 bp/trade |
| DownScout | 0.684 | 123 | 41.5% | 16.0% | -15 bp/trade |

Skill is real only if forward AUC stays above 0.55 and flagged hit rates stay above the base rate over hundreds of scored calls (history: UpScout AUC 0.61, DownScout 0.57 in 2025–26).

## What it said, and what came

| Scout | it said | it came | scored |
|---|---|---|---|
| UpScout | up to 10% | 9.0% | 4240 |
| UpScout | 10% to 20% | 13.6% | 5852 |
| UpScout | 20% to 30% | 18.4% | 499 |
| DownScout | up to 10% | 8.8% | 4279 |
| DownScout | 10% to 20% | 18.3% | 5560 |
| DownScout | 20% to 30% | 39.0% | 792 |

## Latest call (2027-01-01T19:45 UTC)

| coin | says up move 4h | says down move 4h | says trend turns up | says trend turns down | flags |
|---|---|---|---|---|---|
| HBARUSDT | 12% | 11% | 30% | 0% |  |
| NEARUSDT | 11% | 9% | 29% | 0% |  |
| LTCUSDT | 11% | 8% | 0% | 19% |  |
| INJUSDT | 11% | 10% | 29% | 0% |  |
| WIFUSDT | 11% | 9% | 30% | 0% |  |
| ETHUSDT | 11% | 10% | 29% | 0% |  |
| DOTUSDT | 11% | 10% | 30% | 0% |  |
| SOLUSDT | 11% | 9% | 0% | 17% |  |
| AVAXUSDT | 10% | 8% | 29% | 0% |  |
| LINKUSDT | 10% | 9% | 30% | 0% |  |
| AAVEUSDT | 10% | 9% | 28% | 0% |  |
| ADAUSDT | 10% | 10% | 30% | 0% |  |
| ETCUSDT | 10% | 9% | 29% | 0% |  |
| OPUSDT | 10% | 9% | 28% | 0% |  |
| TRXUSDT | 10% | 10% | 0% | 19% |  |
| SUIUSDT | 10% | 9% | 29% | 0% |  |
| APTUSDT | 10% | 10% | 27% | 0% |  |
| UNIUSDT | 10% | 11% | 28% | 0% |  |
| XRPUSDT | 10% | 9% | 0% | 17% |  |
| FILUSDT | 9% | 10% | 26% | 0% |  |
| DOGEUSDT | 9% | 11% | 27% | 0% |  |
| XLMUSDT | 9% | 8% | 0% | 18% |  |
| BNBUSDT | 8% | 9% | 0% | 15% |  |
| BCHUSDT | 8% | 8% | 0% | 16% |  |
| 1000PEPEUSDT | 8% | 13% | 26% | 0% |  |
| ARBUSDT | 8% | 11% | 24% | 0% |  |
| TIAUSDT | 8% | 10% | 23% | 0% |  |
| SEIUSDT | 8% | 9% | 24% | 0% |  |
| ATOMUSDT | 8% | 9% | 24% | 0% |  |
| BTCUSDT | 8% | 10% | 24% | 0% |  |
