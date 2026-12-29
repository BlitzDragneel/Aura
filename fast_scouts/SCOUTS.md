# Fast scouts (15-minute candles, 4-hour horizon) — forward record

Updated 2026-12-29 08:01 UTC. Predictions so far: 7961; scored (horizon passed): 7811. Current models trained to 2026-11-03; historical rows may use earlier models. Every prediction is written before its outcome is known. Information only: no bot trades these.


Prospective paper markouts: prospective_fastup_summary.json (separate hashed model cohorts; no real fills).
| Scout | forward AUC | flagged calls | hit rate when flagged | base rate | paper P&L of flags after costs |
|---|---|---|---|---|---|
| UpScout | 0.573 | 207 | 19.8% | 11.0% | -38 bp/trade |
| DownScout | 0.678 | 117 | 42.7% | 16.8% | -15 bp/trade |

Skill is real only if forward AUC stays above 0.55 and flagged hit rates stay above the base rate over hundreds of scored calls (history: UpScout AUC 0.61, DownScout 0.57 in 2025–26).

## What it said, and what came

| Scout | it said | it came | scored |
|---|---|---|---|
| UpScout | up to 10% | 8.2% | 3345 |
| UpScout | 10% to 20% | 12.5% | 3969 |
| UpScout | 20% to 30% | 18.9% | 428 |
| DownScout | up to 10% | 9.7% | 3212 |
| DownScout | 10% to 20% | 18.6% | 3900 |
| DownScout | 20% to 30% | 41.0% | 669 |

## Latest call (2026-12-29T07:45 UTC)

| coin | says up move 4h | says down move 4h | says trend turns up | says trend turns down | flags |
|---|---|---|---|---|---|
| TRXUSDT | 17% | 13% | 0% | 25% |  |
| APTUSDT | 13% | 12% | 27% | 0% |  |
| DOGEUSDT | 13% | 14% | 27% | 0% |  |
| UNIUSDT | 12% | 12% | 29% | 0% |  |
| FILUSDT | 12% | 10% | 27% | 0% |  |
| SEIUSDT | 11% | 10% | 31% | 0% |  |
| LINKUSDT | 11% | 11% | 27% | 0% |  |
| SUIUSDT | 11% | 13% | 26% | 0% |  |
| OPUSDT | 11% | 10% | 30% | 0% |  |
| ETCUSDT | 11% | 11% | 27% | 0% |  |
| HBARUSDT | 11% | 12% | 27% | 0% |  |
| TIAUSDT | 11% | 11% | 27% | 0% |  |
| INJUSDT | 11% | 11% | 28% | 0% |  |
| XLMUSDT | 11% | 12% | 25% | 0% |  |
| AAVEUSDT | 11% | 11% | 28% | 0% |  |
| ARBUSDT | 10% | 11% | 26% | 0% |  |
| XRPUSDT | 10% | 12% | 27% | 0% |  |
| ATOMUSDT | 10% | 12% | 26% | 0% |  |
| BCHUSDT | 10% | 11% | 26% | 0% |  |
| LTCUSDT | 10% | 12% | 24% | 0% |  |
| 1000PEPEUSDT | 10% | 12% | 26% | 0% |  |
| DOTUSDT | 10% | 12% | 24% | 0% |  |
| SOLUSDT | 10% | 11% | 25% | 0% |  |
| ETHUSDT | 10% | 12% | 25% | 0% |  |
| NEARUSDT | 9% | 9% | 29% | 0% |  |
| AVAXUSDT | 9% | 11% | 26% | 0% |  |
| BTCUSDT | 9% | 12% | 25% | 0% |  |
| WIFUSDT | 9% | 12% | 24% | 0% |  |
| ADAUSDT | 9% | 11% | 26% | 0% |  |
| BNBUSDT | 8% | 12% | 23% | 0% |  |
