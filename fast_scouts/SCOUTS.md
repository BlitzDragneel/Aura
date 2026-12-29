# Fast scouts (15-minute candles, 4-hour horizon) — forward record

Updated 2026-12-29 03:01 UTC. Predictions so far: 7811; scored (horizon passed): 7601. Current models trained to 2026-11-03; historical rows may use earlier models. Every prediction is written before its outcome is known. Information only: no bot trades these.


Prospective paper markouts: prospective_fastup_summary.json (separate hashed model cohorts; no real fills).
| Scout | forward AUC | flagged calls | hit rate when flagged | base rate | paper P&L of flags after costs |
|---|---|---|---|---|---|
| UpScout | 0.572 | 206 | 19.9% | 10.8% | -39 bp/trade |
| DownScout | 0.682 | 117 | 42.7% | 17.0% | -15 bp/trade |

Skill is real only if forward AUC stays above 0.55 and flagged hit rates stay above the base rate over hundreds of scored calls (history: UpScout AUC 0.61, DownScout 0.57 in 2025–26).

## What it said, and what came

| Scout | it said | it came | scored |
|---|---|---|---|
| UpScout | up to 10% | 8.3% | 3331 |
| UpScout | 10% to 20% | 12.1% | 3775 |
| UpScout | 20% to 30% | 19.0% | 426 |
| DownScout | up to 10% | 9.7% | 3208 |
| DownScout | 10% to 20% | 19.0% | 3695 |
| DownScout | 20% to 30% | 41.0% | 668 |

## Latest call (2026-12-29T02:45 UTC)

| coin | says up move 4h | says down move 4h | says trend turns up | says trend turns down | flags |
|---|---|---|---|---|---|
| TIAUSDT | 14% | 14% | 0% | 29% |  |
| UNIUSDT | 14% | 14% | 0% | 32% |  |
| TRXUSDT | 14% | 12% | 27% | 0% |  |
| XRPUSDT | 13% | 14% | 28% | 0% |  |
| SEIUSDT | 13% | 14% | 0% | 29% |  |
| HBARUSDT | 13% | 12% | 0% | 27% |  |
| AAVEUSDT | 13% | 11% | 0% | 30% |  |
| BCHUSDT | 13% | 12% | 0% | 30% |  |
| FILUSDT | 13% | 14% | 0% | 29% |  |
| OPUSDT | 12% | 12% | 0% | 27% |  |
| NEARUSDT | 12% | 11% | 0% | 27% |  |
| ETCUSDT | 12% | 12% | 0% | 27% |  |
| ARBUSDT | 12% | 12% | 0% | 27% |  |
| ADAUSDT | 12% | 11% | 0% | 27% |  |
| DOTUSDT | 12% | 12% | 25% | 0% |  |
| XLMUSDT | 12% | 12% | 0% | 26% |  |
| ATOMUSDT | 11% | 11% | 0% | 26% |  |
| BTCUSDT | 11% | 11% | 0% | 25% |  |
| ETHUSDT | 11% | 11% | 0% | 26% |  |
| APTUSDT | 11% | 11% | 0% | 26% |  |
| AVAXUSDT | 11% | 11% | 0% | 26% |  |
| SUIUSDT | 11% | 11% | 0% | 26% |  |
| LINKUSDT | 11% | 11% | 0% | 25% |  |
| BNBUSDT | 11% | 11% | 0% | 24% |  |
| WIFUSDT | 10% | 12% | 23% | 0% |  |
| INJUSDT | 10% | 11% | 0% | 27% |  |
| SOLUSDT | 10% | 10% | 0% | 25% |  |
| LTCUSDT | 10% | 11% | 0% | 25% |  |
| DOGEUSDT | 10% | 10% | 0% | 26% |  |
| 1000PEPEUSDT | 9% | 10% | 0% | 25% |  |
