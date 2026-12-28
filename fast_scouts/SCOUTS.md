# Fast scouts (15-minute candles, 4-hour horizon) — forward record

Updated 2026-12-28 07:01 UTC. Predictions so far: 7121; scored (horizon passed): 7001. Current models trained to 2026-11-03; historical rows may use earlier models. Every prediction is written before its outcome is known. Information only: no bot trades these.


Prospective paper markouts: prospective_fastup_summary.json (separate hashed model cohorts; no real fills).
| Scout | forward AUC | flagged calls | hit rate when flagged | base rate | paper P&L of flags after costs |
|---|---|---|---|---|---|
| UpScout | 0.586 | 187 | 20.3% | 10.5% | -46 bp/trade |
| DownScout | 0.700 | 113 | 44.2% | 17.3% | -15 bp/trade |

Skill is real only if forward AUC stays above 0.55 and flagged hit rates stay above the base rate over hundreds of scored calls (history: UpScout AUC 0.61, DownScout 0.57 in 2025–26).

## What it said, and what came

| Scout | it said | it came | scored |
|---|---|---|---|
| UpScout | up to 10% | 8.0% | 3306 |
| UpScout | 10% to 20% | 12.0% | 3272 |
| UpScout | 20% to 30% | 20.1% | 354 |
| DownScout | up to 10% | 9.7% | 3207 |
| DownScout | 10% to 20% | 19.9% | 3151 |
| DownScout | 20% to 30% | 44.0% | 614 |

## Latest call (2026-12-28T06:45 UTC)

| coin | says up move 4h | says down move 4h | says trend turns up | says trend turns down | flags |
|---|---|---|---|---|---|
| TRXUSDT | 23% | 15% | 35% | 0% |  |
| 1000PEPEUSDT | 18% | 14% | 0% | 26% |  |
| LTCUSDT | 18% | 17% | 32% | 0% |  |
| ATOMUSDT | 16% | 17% | 30% | 0% |  |
| ARBUSDT | 16% | 16% | 31% | 0% |  |
| ADAUSDT | 15% | 13% | 0% | 28% |  |
| ETCUSDT | 14% | 14% | 28% | 0% |  |
| AVAXUSDT | 14% | 16% | 28% | 0% |  |
| LINKUSDT | 14% | 14% | 28% | 0% |  |
| AAVEUSDT | 14% | 15% | 28% | 0% |  |
| TIAUSDT | 14% | 14% | 28% | 0% |  |
| OPUSDT | 14% | 15% | 28% | 0% |  |
| INJUSDT | 14% | 13% | 27% | 0% |  |
| WIFUSDT | 13% | 14% | 0% | 26% |  |
| XRPUSDT | 13% | 15% | 29% | 0% |  |
| BCHUSDT | 13% | 14% | 28% | 0% |  |
| SEIUSDT | 13% | 14% | 27% | 0% |  |
| SOLUSDT | 13% | 15% | 28% | 0% |  |
| DOGEUSDT | 13% | 13% | 0% | 20% |  |
| DOTUSDT | 13% | 12% | 27% | 0% |  |
| XLMUSDT | 13% | 15% | 0% | 22% |  |
| SUIUSDT | 13% | 14% | 27% | 0% |  |
| FILUSDT | 13% | 13% | 27% | 0% |  |
| ETHUSDT | 12% | 16% | 26% | 0% |  |
| BNBUSDT | 12% | 15% | 28% | 0% |  |
| NEARUSDT | 12% | 13% | 26% | 0% |  |
| APTUSDT | 12% | 14% | 27% | 0% |  |
| BTCUSDT | 12% | 15% | 24% | 0% |  |
| HBARUSDT | 11% | 13% | 26% | 0% |  |
| UNIUSDT | 11% | 11% | 25% | 0% |  |
