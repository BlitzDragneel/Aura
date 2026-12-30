# Fast scouts (15-minute candles, 4-hour horizon) — forward record

Updated 2026-12-30 04:01 UTC. Predictions so far: 8681; scored (horizon passed): 8501. Current models trained to 2026-11-03; historical rows may use earlier models. Every prediction is written before its outcome is known. Information only: no bot trades these.


Prospective paper markouts: prospective_fastup_summary.json (separate hashed model cohorts; no real fills).
| Scout | forward AUC | flagged calls | hit rate when flagged | base rate | paper P&L of flags after costs |
|---|---|---|---|---|---|
| UpScout | 0.570 | 209 | 19.6% | 10.3% | -39 bp/trade |
| DownScout | 0.663 | 117 | 42.7% | 16.5% | -15 bp/trade |

Skill is real only if forward AUC stays above 0.55 and flagged hit rates stay above the base rate over hundreds of scored calls (history: UpScout AUC 0.61, DownScout 0.57 in 2025–26).

## What it said, and what came

| Scout | it said | it came | scored |
|---|---|---|---|
| UpScout | up to 10% | 7.9% | 3496 |
| UpScout | 10% to 20% | 11.3% | 4497 |
| UpScout | 20% to 30% | 19.1% | 439 |
| DownScout | up to 10% | 10.2% | 3339 |
| DownScout | 10% to 20% | 17.6% | 4439 |
| DownScout | 20% to 30% | 39.8% | 693 |

## Latest call (2026-12-30T03:45 UTC)

| coin | says up move 4h | says down move 4h | says trend turns up | says trend turns down | flags |
|---|---|---|---|---|---|
| NEARUSDT | 16% | 15% | 30% | 0% |  |
| BTCUSDT | 16% | 14% | 0% | 32% |  |
| WIFUSDT | 15% | 14% | 30% | 0% |  |
| DOGEUSDT | 14% | 13% | 32% | 0% |  |
| BNBUSDT | 13% | 13% | 31% | 0% |  |
| ADAUSDT | 13% | 12% | 30% | 0% |  |
| AVAXUSDT | 13% | 13% | 0% | 26% |  |
| BCHUSDT | 12% | 12% | 0% | 29% |  |
| XLMUSDT | 12% | 12% | 31% | 0% |  |
| SOLUSDT | 12% | 13% | 30% | 0% |  |
| AAVEUSDT | 12% | 11% | 28% | 0% |  |
| XRPUSDT | 12% | 12% | 31% | 0% |  |
| TRXUSDT | 12% | 11% | 0% | 26% |  |
| LTCUSDT | 12% | 12% | 0% | 31% |  |
| HBARUSDT | 12% | 12% | 30% | 0% |  |
| 1000PEPEUSDT | 11% | 10% | 29% | 0% |  |
| ETHUSDT | 11% | 13% | 0% | 28% |  |
| LINKUSDT | 11% | 11% | 30% | 0% |  |
| SUIUSDT | 11% | 12% | 29% | 0% |  |
| ARBUSDT | 11% | 11% | 29% | 0% |  |
| DOTUSDT | 11% | 11% | 29% | 0% |  |
| ETCUSDT | 11% | 12% | 30% | 0% |  |
| FILUSDT | 11% | 11% | 0% | 27% |  |
| SEIUSDT | 10% | 12% | 28% | 0% |  |
| APTUSDT | 10% | 11% | 27% | 0% |  |
| OPUSDT | 10% | 11% | 24% | 0% |  |
| ATOMUSDT | 10% | 11% | 27% | 0% |  |
| TIAUSDT | 10% | 9% | 27% | 0% |  |
| INJUSDT | 9% | 10% | 27% | 0% |  |
| UNIUSDT | 8% | 9% | 26% | 0% |  |
