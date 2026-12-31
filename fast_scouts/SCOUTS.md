# Fast scouts (15-minute candles, 4-hour horizon) — forward record

Updated 2026-12-31 14:01 UTC. Predictions so far: 9791; scored (horizon passed): 9641. Current models trained to 2026-11-03; historical rows may use earlier models. Every prediction is written before its outcome is known. Information only: no bot trades these.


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

## Latest call (2026-12-31T13:45 UTC)

| coin | says up move 4h | says down move 4h | says trend turns up | says trend turns down | flags |
|---|---|---|---|---|---|
| ATOMUSDT | 19% | 20% | 26% | 0% |  |
| TRXUSDT | 19% | 25% | 0% | 40% | TURN↓ |
| SOLUSDT | 18% | 22% | 0% | 36% |  |
| LTCUSDT | 18% | 18% | 0% | 31% |  |
| ETCUSDT | 17% | 20% | 0% | 35% |  |
| ADAUSDT | 15% | 18% | 0% | 31% |  |
| BNBUSDT | 15% | 16% | 0% | 28% |  |
| SUIUSDT | 14% | 17% | 0% | 32% |  |
| SEIUSDT | 13% | 13% | 26% | 0% |  |
| XRPUSDT | 13% | 23% | 0% | 38% | TURN↓ |
| ETHUSDT | 13% | 15% | 0% | 28% |  |
| BTCUSDT | 13% | 16% | 0% | 29% |  |
| DOGEUSDT | 13% | 17% | 0% | 31% |  |
| 1000PEPEUSDT | 13% | 21% | 0% | 37% |  |
| XLMUSDT | 13% | 21% | 0% | 36% |  |
| INJUSDT | 13% | 13% | 0% | 26% |  |
| DOTUSDT | 12% | 17% | 24% | 0% |  |
| LINKUSDT | 12% | 16% | 0% | 34% |  |
| AVAXUSDT | 12% | 18% | 0% | 35% |  |
| TIAUSDT | 12% | 15% | 0% | 31% |  |
| FILUSDT | 12% | 16% | 20% | 0% |  |
| APTUSDT | 11% | 16% | 0% | 32% |  |
| BCHUSDT | 11% | 13% | 0% | 26% |  |
| AAVEUSDT | 11% | 13% | 0% | 35% |  |
| UNIUSDT | 11% | 15% | 0% | 32% |  |
| NEARUSDT | 11% | 16% | 0% | 32% |  |
| ARBUSDT | 10% | 17% | 23% | 0% |  |
| HBARUSDT | 10% | 17% | 0% | 29% |  |
| OPUSDT | 9% | 10% | 0% | 27% |  |
| WIFUSDT | 8% | 13% | 0% | 28% |  |
