# Fast scouts (15-minute candles, 4-hour horizon) — forward record

Updated 2027-01-01 17:01 UTC. Predictions so far: 10721; scored (horizon passed): 10571. Current models trained to 2026-11-03; historical rows may use earlier models. Every prediction is written before its outcome is known. Information only: no bot trades these.


Prospective paper markouts: prospective_fastup_summary.json (separate hashed model cohorts; no real fills).
| Scout | forward AUC | flagged calls | hit rate when flagged | base rate | paper P&L of flags after costs |
|---|---|---|---|---|---|
| UpScout | 0.570 | 213 | 19.7% | 12.1% | -38 bp/trade |
| DownScout | 0.685 | 123 | 41.5% | 16.1% | -15 bp/trade |

Skill is real only if forward AUC stays above 0.55 and flagged hit rates stay above the base rate over hundreds of scored calls (history: UpScout AUC 0.61, DownScout 0.57 in 2025–26).

## What it said, and what came

| Scout | it said | it came | scored |
|---|---|---|---|
| UpScout | up to 10% | 9.0% | 4240 |
| UpScout | 10% to 20% | 13.7% | 5773 |
| UpScout | 20% to 30% | 18.8% | 489 |
| DownScout | up to 10% | 8.9% | 4263 |
| DownScout | 10% to 20% | 18.4% | 5492 |
| DownScout | 20% to 30% | 39.1% | 786 |

## Latest call (2027-01-01T16:45 UTC)

| coin | says up move 4h | says down move 4h | says trend turns up | says trend turns down | flags |
|---|---|---|---|---|---|
| TRXUSDT | 17% | 13% | 33% | 0% |  |
| AAVEUSDT | 15% | 12% | 0% | 26% |  |
| WIFUSDT | 14% | 11% | 0% | 24% |  |
| INJUSDT | 13% | 12% | 28% | 0% |  |
| LTCUSDT | 13% | 11% | 0% | 24% |  |
| UNIUSDT | 12% | 10% | 29% | 0% |  |
| AVAXUSDT | 12% | 10% | 26% | 0% |  |
| NEARUSDT | 12% | 9% | 29% | 0% |  |
| DOTUSDT | 12% | 9% | 32% | 0% |  |
| TIAUSDT | 12% | 10% | 30% | 0% |  |
| ETHUSDT | 12% | 9% | 26% | 0% |  |
| ADAUSDT | 12% | 10% | 0% | 20% |  |
| APTUSDT | 11% | 11% | 30% | 0% |  |
| DOGEUSDT | 11% | 10% | 28% | 0% |  |
| OPUSDT | 11% | 8% | 29% | 0% |  |
| SEIUSDT | 11% | 9% | 28% | 0% |  |
| SOLUSDT | 10% | 9% | 25% | 0% |  |
| HBARUSDT | 10% | 9% | 28% | 0% |  |
| BTCUSDT | 10% | 9% | 25% | 0% |  |
| ARBUSDT | 10% | 9% | 27% | 0% |  |
| ETCUSDT | 10% | 8% | 29% | 0% |  |
| XLMUSDT | 10% | 9% | 27% | 0% |  |
| LINKUSDT | 10% | 9% | 27% | 0% |  |
| BNBUSDT | 10% | 9% | 24% | 0% |  |
| XRPUSDT | 10% | 8% | 27% | 0% |  |
| ATOMUSDT | 10% | 7% | 28% | 0% |  |
| SUIUSDT | 10% | 8% | 27% | 0% |  |
| 1000PEPEUSDT | 9% | 11% | 23% | 0% |  |
| BCHUSDT | 9% | 8% | 26% | 0% |  |
| FILUSDT | 9% | 8% | 25% | 0% |  |
