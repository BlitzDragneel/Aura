# Fast scouts (15-minute candles, 4-hour horizon) — forward record

Updated 2026-12-30 03:42 UTC. Predictions so far: 8651; scored (horizon passed): 8471. Current models trained to 2026-11-03; historical rows may use earlier models. Every prediction is written before its outcome is known. Information only: no bot trades these.


Prospective paper markouts: prospective_fastup_summary.json (separate hashed model cohorts; no real fills).
| Scout | forward AUC | flagged calls | hit rate when flagged | base rate | paper P&L of flags after costs |
|---|---|---|---|---|---|
| UpScout | 0.570 | 209 | 19.6% | 10.4% | -39 bp/trade |
| DownScout | 0.663 | 117 | 42.7% | 16.5% | -15 bp/trade |

Skill is real only if forward AUC stays above 0.55 and flagged hit rates stay above the base rate over hundreds of scored calls (history: UpScout AUC 0.61, DownScout 0.57 in 2025–26).

## What it said, and what came

| Scout | it said | it came | scored |
|---|---|---|---|
| UpScout | up to 10% | 7.9% | 3487 |
| UpScout | 10% to 20% | 11.3% | 4476 |
| UpScout | 20% to 30% | 19.1% | 439 |
| DownScout | up to 10% | 10.2% | 3338 |
| DownScout | 10% to 20% | 17.7% | 4410 |
| DownScout | 20% to 30% | 39.8% | 693 |

## Latest call (2026-12-30T03:15 UTC)

| coin | says up move 4h | says down move 4h | says trend turns up | says trend turns down | flags |
|---|---|---|---|---|---|
| TRXUSDT | 17% | 12% | 0% | 27% |  |
| XLMUSDT | 14% | 12% | 30% | 0% |  |
| NEARUSDT | 14% | 15% | 31% | 0% |  |
| WIFUSDT | 13% | 12% | 31% | 0% |  |
| BCHUSDT | 12% | 11% | 0% | 25% |  |
| BTCUSDT | 12% | 12% | 0% | 26% |  |
| AAVEUSDT | 11% | 10% | 28% | 0% |  |
| ETCUSDT | 11% | 12% | 28% | 0% |  |
| BNBUSDT | 11% | 12% | 31% | 0% |  |
| 1000PEPEUSDT | 11% | 10% | 0% | 25% |  |
| LTCUSDT | 10% | 11% | 0% | 23% |  |
| DOGEUSDT | 10% | 12% | 29% | 0% |  |
| TIAUSDT | 10% | 9% | 25% | 0% |  |
| INJUSDT | 10% | 10% | 0% | 19% |  |
| SOLUSDT | 10% | 12% | 0% | 20% |  |
| SEIUSDT | 10% | 12% | 26% | 0% |  |
| ETHUSDT | 10% | 12% | 0% | 27% |  |
| FILUSDT | 10% | 10% | 0% | 25% |  |
| AVAXUSDT | 10% | 12% | 0% | 24% |  |
| XRPUSDT | 10% | 11% | 0% | 23% |  |
| ATOMUSDT | 10% | 11% | 27% | 0% |  |
| SUIUSDT | 10% | 11% | 26% | 0% |  |
| HBARUSDT | 10% | 12% | 26% | 0% |  |
| ADAUSDT | 9% | 11% | 27% | 0% |  |
| DOTUSDT | 9% | 10% | 27% | 0% |  |
| LINKUSDT | 9% | 11% | 26% | 0% |  |
| APTUSDT | 9% | 11% | 25% | 0% |  |
| ARBUSDT | 9% | 10% | 26% | 0% |  |
| OPUSDT | 9% | 10% | 24% | 0% |  |
| UNIUSDT | 8% | 9% | 24% | 0% |  |
