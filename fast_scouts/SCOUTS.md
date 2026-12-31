# Fast scouts (15-minute candles, 4-hour horizon) — forward record

Updated 2026-12-31 14:56 UTC. Predictions so far: 9821; scored (horizon passed): 9641. Current models trained to 2026-11-03; historical rows may use earlier models. Every prediction is written before its outcome is known. Information only: no bot trades these.


Prospective paper markouts: prospective_fastup_summary.json (separate hashed model cohorts; no real fills).
| Scout | forward AUC | flagged calls | hit rate when flagged | base rate | paper P&L of flags after costs |
|---|---|---|---|---|---|
| UpScout | 0.575 | 210 | 20.0% | 12.6% | -38 bp/trade |
| DownScout | 0.663 | 121 | 41.3% | 16.0% | -18 bp/trade |

Skill is real only if forward AUC stays above 0.55 and flagged hit rates stay above the base rate over hundreds of scored calls (history: UpScout AUC 0.61, DownScout 0.57 in 2025–26).

## What it said, and what came

| Scout | it said | it came | scored |
|---|---|---|---|
| UpScout | up to 10% | 8.9% | 3704 |
| UpScout | 10% to 20% | 14.5% | 5393 |
| UpScout | 20% to 30% | 19.4% | 475 |
| DownScout | up to 10% | 10.0% | 3754 |
| DownScout | 10% to 20% | 17.2% | 5114 |
| DownScout | 20% to 30% | 38.8% | 743 |

## Latest call (2026-12-31T14:30 UTC)

| coin | says up move 4h | says down move 4h | says trend turns up | says trend turns down | flags |
|---|---|---|---|---|---|
| TRXUSDT | 20% | 23% | 0% | 35% |  |
| SOLUSDT | 19% | 18% | 0% | 30% |  |
| ETCUSDT | 17% | 17% | 0% | 30% |  |
| ATOMUSDT | 15% | 12% | 0% | 23% |  |
| BNBUSDT | 15% | 14% | 28% | 0% |  |
| ADAUSDT | 15% | 14% | 0% | 28% |  |
| AVAXUSDT | 15% | 16% | 0% | 26% |  |
| BTCUSDT | 15% | 14% | 25% | 0% |  |
| ETHUSDT | 15% | 14% | 0% | 25% |  |
| LTCUSDT | 15% | 11% | 0% | 25% |  |
| XRPUSDT | 14% | 18% | 27% | 0% |  |
| DOGEUSDT | 14% | 14% | 0% | 27% |  |
| SUIUSDT | 13% | 13% | 0% | 28% |  |
| DOTUSDT | 13% | 15% | 28% | 0% |  |
| FILUSDT | 13% | 15% | 27% | 0% |  |
| SEIUSDT | 13% | 12% | 29% | 0% |  |
| APTUSDT | 13% | 15% | 0% | 28% |  |
| XLMUSDT | 12% | 15% | 0% | 30% |  |
| INJUSDT | 12% | 10% | 26% | 0% |  |
| LINKUSDT | 12% | 12% | 0% | 29% |  |
| ARBUSDT | 12% | 16% | 27% | 0% |  |
| AAVEUSDT | 12% | 11% | 0% | 27% |  |
| 1000PEPEUSDT | 12% | 16% | 0% | 29% |  |
| HBARUSDT | 11% | 14% | 26% | 0% |  |
| TIAUSDT | 11% | 11% | 0% | 26% |  |
| UNIUSDT | 10% | 11% | 23% | 0% |  |
| BCHUSDT | 10% | 10% | 25% | 0% |  |
| NEARUSDT | 10% | 13% | 0% | 27% |  |
| OPUSDT | 9% | 12% | 24% | 0% |  |
| WIFUSDT | 8% | 12% | 0% | 27% |  |
