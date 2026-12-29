# Fast scouts (15-minute candles, 4-hour horizon) — forward record

Updated 2026-12-29 15:01 UTC. Predictions so far: 8201; scored (horizon passed): 8051. Current models trained to 2026-11-03; historical rows may use earlier models. Every prediction is written before its outcome is known. Information only: no bot trades these.


Prospective paper markouts: prospective_fastup_summary.json (separate hashed model cohorts; no real fills).
| Scout | forward AUC | flagged calls | hit rate when flagged | base rate | paper P&L of flags after costs |
|---|---|---|---|---|---|
| UpScout | 0.575 | 207 | 19.8% | 10.7% | -38 bp/trade |
| DownScout | 0.669 | 117 | 42.7% | 17.0% | -15 bp/trade |

Skill is real only if forward AUC stays above 0.55 and flagged hit rates stay above the base rate over hundreds of scored calls (history: UpScout AUC 0.61, DownScout 0.57 in 2025–26).

## What it said, and what came

| Scout | it said | it came | scored |
|---|---|---|---|
| UpScout | up to 10% | 8.0% | 3430 |
| UpScout | 10% to 20% | 12.1% | 4122 |
| UpScout | 20% to 30% | 19.1% | 430 |
| DownScout | up to 10% | 10.3% | 3285 |
| DownScout | 10% to 20% | 18.5% | 4067 |
| DownScout | 20% to 30% | 41.0% | 669 |

## Latest call (2026-12-29T14:45 UTC)

| coin | says up move 4h | says down move 4h | says trend turns up | says trend turns down | flags |
|---|---|---|---|---|---|
| FILUSDT | 22% | 24% | 0% | 33% |  |
| TRXUSDT | 18% | 16% | 0% | 28% |  |
| SUIUSDT | 17% | 16% | 28% | 0% |  |
| TIAUSDT | 16% | 16% | 0% | 28% |  |
| WIFUSDT | 16% | 18% | 0% | 29% |  |
| ATOMUSDT | 16% | 17% | 0% | 29% |  |
| HBARUSDT | 16% | 15% | 26% | 0% |  |
| SEIUSDT | 16% | 14% | 31% | 0% |  |
| INJUSDT | 16% | 14% | 28% | 0% |  |
| ADAUSDT | 16% | 16% | 29% | 0% |  |
| 1000PEPEUSDT | 16% | 15% | 0% | 27% |  |
| LTCUSDT | 16% | 17% | 0% | 29% |  |
| AVAXUSDT | 16% | 17% | 29% | 0% |  |
| XRPUSDT | 16% | 17% | 26% | 0% |  |
| ETHUSDT | 15% | 17% | 27% | 0% |  |
| OPUSDT | 15% | 15% | 0% | 29% |  |
| SOLUSDT | 15% | 16% | 0% | 27% |  |
| BTCUSDT | 15% | 18% | 27% | 0% |  |
| APTUSDT | 15% | 15% | 0% | 29% |  |
| DOTUSDT | 15% | 15% | 0% | 27% |  |
| BNBUSDT | 14% | 16% | 27% | 0% |  |
| NEARUSDT | 14% | 12% | 0% | 26% |  |
| ETCUSDT | 14% | 16% | 0% | 29% |  |
| LINKUSDT | 14% | 13% | 25% | 0% |  |
| AAVEUSDT | 14% | 12% | 24% | 0% |  |
| XLMUSDT | 13% | 16% | 26% | 0% |  |
| UNIUSDT | 13% | 12% | 26% | 0% |  |
| DOGEUSDT | 13% | 17% | 25% | 0% |  |
| BCHUSDT | 13% | 16% | 23% | 0% |  |
| ARBUSDT | 12% | 15% | 23% | 0% |  |
