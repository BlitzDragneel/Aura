# Fast scouts (15-minute candles, 4-hour horizon) — forward record

Updated 2026-12-29 02:01 UTC. Predictions so far: 7751; scored (horizon passed): 7571. Current models trained to 2026-11-03; historical rows may use earlier models. Every prediction is written before its outcome is known. Information only: no bot trades these.


Prospective paper markouts: prospective_fastup_summary.json (separate hashed model cohorts; no real fills).
| Scout | forward AUC | flagged calls | hit rate when flagged | base rate | paper P&L of flags after costs |
|---|---|---|---|---|---|
| UpScout | 0.571 | 206 | 19.9% | 10.6% | -39 bp/trade |
| DownScout | 0.682 | 117 | 42.7% | 17.0% | -15 bp/trade |

Skill is real only if forward AUC stays above 0.55 and flagged hit rates stay above the base rate over hundreds of scored calls (history: UpScout AUC 0.61, DownScout 0.57 in 2025–26).

## What it said, and what came

| Scout | it said | it came | scored |
|---|---|---|---|
| UpScout | up to 10% | 8.3% | 3331 |
| UpScout | 10% to 20% | 11.7% | 3745 |
| UpScout | 20% to 30% | 19.0% | 426 |
| DownScout | up to 10% | 9.7% | 3208 |
| DownScout | 10% to 20% | 19.1% | 3665 |
| DownScout | 20% to 30% | 41.0% | 668 |

## Latest call (2026-12-29T01:45 UTC)

| coin | says up move 4h | says down move 4h | says trend turns up | says trend turns down | flags |
|---|---|---|---|---|---|
| TRXUSDT | 15% | 12% | 29% | 0% |  |
| BCHUSDT | 14% | 15% | 0% | 32% |  |
| AAVEUSDT | 13% | 14% | 0% | 33% |  |
| UNIUSDT | 13% | 13% | 0% | 32% |  |
| OPUSDT | 12% | 13% | 0% | 28% |  |
| ETCUSDT | 12% | 12% | 0% | 28% |  |
| HBARUSDT | 12% | 12% | 0% | 28% |  |
| SEIUSDT | 12% | 13% | 0% | 29% |  |
| ARBUSDT | 12% | 12% | 0% | 28% |  |
| ATOMUSDT | 12% | 12% | 0% | 27% |  |
| DOTUSDT | 12% | 12% | 0% | 28% |  |
| APTUSDT | 12% | 13% | 0% | 28% |  |
| NEARUSDT | 12% | 11% | 0% | 28% |  |
| FILUSDT | 12% | 13% | 0% | 28% |  |
| INJUSDT | 11% | 12% | 0% | 28% |  |
| TIAUSDT | 11% | 12% | 0% | 27% |  |
| LINKUSDT | 11% | 12% | 0% | 27% |  |
| XLMUSDT | 11% | 12% | 0% | 27% |  |
| SUIUSDT | 11% | 11% | 0% | 27% |  |
| AVAXUSDT | 11% | 11% | 0% | 26% |  |
| XRPUSDT | 10% | 12% | 0% | 26% |  |
| ETHUSDT | 10% | 11% | 0% | 26% |  |
| SOLUSDT | 10% | 10% | 0% | 26% |  |
| BTCUSDT | 10% | 10% | 0% | 26% |  |
| LTCUSDT | 10% | 11% | 0% | 27% |  |
| DOGEUSDT | 10% | 12% | 0% | 27% |  |
| WIFUSDT | 10% | 12% | 0% | 27% |  |
| BNBUSDT | 10% | 11% | 0% | 25% |  |
| ADAUSDT | 9% | 10% | 0% | 26% |  |
| 1000PEPEUSDT | 9% | 11% | 0% | 25% |  |
