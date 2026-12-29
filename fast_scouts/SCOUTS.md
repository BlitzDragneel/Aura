# Fast scouts (15-minute candles, 4-hour horizon) — forward record

Updated 2026-12-29 10:01 UTC. Predictions so far: 8051; scored (horizon passed): 7841. Current models trained to 2026-11-03; historical rows may use earlier models. Every prediction is written before its outcome is known. Information only: no bot trades these.


Prospective paper markouts: prospective_fastup_summary.json (separate hashed model cohorts; no real fills).
| Scout | forward AUC | flagged calls | hit rate when flagged | base rate | paper P&L of flags after costs |
|---|---|---|---|---|---|
| UpScout | 0.574 | 207 | 19.8% | 11.0% | -38 bp/trade |
| DownScout | 0.677 | 117 | 42.7% | 16.9% | -15 bp/trade |

Skill is real only if forward AUC stays above 0.55 and flagged hit rates stay above the base rate over hundreds of scored calls (history: UpScout AUC 0.61, DownScout 0.57 in 2025–26).

## What it said, and what came

| Scout | it said | it came | scored |
|---|---|---|---|
| UpScout | up to 10% | 8.2% | 3366 |
| UpScout | 10% to 20% | 12.4% | 3978 |
| UpScout | 20% to 30% | 18.9% | 428 |
| DownScout | up to 10% | 9.8% | 3240 |
| DownScout | 10% to 20% | 18.6% | 3902 |
| DownScout | 20% to 30% | 41.0% | 669 |

## Latest call (2026-12-29T09:45 UTC)

| coin | says up move 4h | says down move 4h | says trend turns up | says trend turns down | flags |
|---|---|---|---|---|---|
| TRXUSDT | 18% | 15% | 0% | 28% |  |
| BCHUSDT | 12% | 12% | 27% | 0% |  |
| FILUSDT | 11% | 11% | 0% | 27% |  |
| ETCUSDT | 11% | 13% | 27% | 0% |  |
| LINKUSDT | 11% | 12% | 26% | 0% |  |
| HBARUSDT | 11% | 11% | 27% | 0% |  |
| SUIUSDT | 11% | 11% | 27% | 0% |  |
| SEIUSDT | 11% | 11% | 28% | 0% |  |
| ATOMUSDT | 11% | 12% | 0% | 28% |  |
| SOLUSDT | 11% | 12% | 27% | 0% |  |
| INJUSDT | 11% | 12% | 26% | 0% |  |
| XRPUSDT | 10% | 13% | 25% | 0% |  |
| TIAUSDT | 10% | 11% | 28% | 0% |  |
| NEARUSDT | 10% | 10% | 26% | 0% |  |
| XLMUSDT | 10% | 12% | 26% | 0% |  |
| BTCUSDT | 10% | 12% | 25% | 0% |  |
| ETHUSDT | 10% | 12% | 25% | 0% |  |
| APTUSDT | 10% | 12% | 24% | 0% |  |
| BNBUSDT | 10% | 13% | 25% | 0% |  |
| OPUSDT | 10% | 10% | 27% | 0% |  |
| DOTUSDT | 10% | 12% | 26% | 0% |  |
| UNIUSDT | 10% | 11% | 25% | 0% |  |
| DOGEUSDT | 10% | 12% | 24% | 0% |  |
| ADAUSDT | 10% | 12% | 24% | 0% |  |
| AVAXUSDT | 9% | 13% | 24% | 0% |  |
| ARBUSDT | 9% | 11% | 24% | 0% |  |
| 1000PEPEUSDT | 9% | 11% | 23% | 0% |  |
| WIFUSDT | 9% | 11% | 25% | 0% |  |
| LTCUSDT | 9% | 11% | 0% | 26% |  |
| AAVEUSDT | 8% | 9% | 23% | 0% |  |
