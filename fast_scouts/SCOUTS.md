# Fast scouts (15-minute candles, 4-hour horizon) — forward record

Updated 2026-12-30 20:01 UTC. Predictions so far: 9221; scored (horizon passed): 9041. Current models trained to 2026-11-03; historical rows may use earlier models. Every prediction is written before its outcome is known. Information only: no bot trades these.


Prospective paper markouts: prospective_fastup_summary.json (separate hashed model cohorts; no real fills).
| Scout | forward AUC | flagged calls | hit rate when flagged | base rate | paper P&L of flags after costs |
|---|---|---|---|---|---|
| UpScout | 0.554 | 210 | 20.0% | 11.1% | -38 bp/trade |
| DownScout | 0.666 | 121 | 41.3% | 16.4% | -18 bp/trade |

Skill is real only if forward AUC stays above 0.55 and flagged hit rates stay above the base rate over hundreds of scored calls (history: UpScout AUC 0.61, DownScout 0.57 in 2025–26).

## What it said, and what came

| Scout | it said | it came | scored |
|---|---|---|---|
| UpScout | up to 10% | 8.8% | 3589 |
| UpScout | 10% to 20% | 12.0% | 4922 |
| UpScout | 20% to 30% | 18.4% | 461 |
| DownScout | up to 10% | 9.9% | 3431 |
| DownScout | 10% to 20% | 17.7% | 4838 |
| DownScout | 20% to 30% | 38.7% | 742 |

## Latest call (2026-12-30T19:45 UTC)

| coin | says up move 4h | says down move 4h | says trend turns up | says trend turns down | flags |
|---|---|---|---|---|---|
| NEARUSDT | 22% | 20% | 0% | 31% |  |
| TRXUSDT | 22% | 16% | 34% | 0% |  |
| SUIUSDT | 15% | 14% | 31% | 0% |  |
| BCHUSDT | 15% | 14% | 29% | 0% |  |
| APTUSDT | 15% | 15% | 31% | 0% |  |
| HBARUSDT | 14% | 14% | 27% | 0% |  |
| ARBUSDT | 13% | 13% | 29% | 0% |  |
| XLMUSDT | 13% | 13% | 31% | 0% |  |
| DOTUSDT | 13% | 11% | 27% | 0% |  |
| 1000PEPEUSDT | 12% | 11% | 26% | 0% |  |
| AVAXUSDT | 12% | 12% | 30% | 0% |  |
| OPUSDT | 12% | 11% | 28% | 0% |  |
| LINKUSDT | 12% | 11% | 27% | 0% |  |
| XRPUSDT | 12% | 11% | 27% | 0% |  |
| SOLUSDT | 11% | 11% | 27% | 0% |  |
| DOGEUSDT | 11% | 11% | 27% | 0% |  |
| ATOMUSDT | 11% | 11% | 27% | 0% |  |
| SEIUSDT | 11% | 10% | 27% | 0% |  |
| TIAUSDT | 11% | 10% | 26% | 0% |  |
| ETCUSDT | 11% | 10% | 26% | 0% |  |
| ETHUSDT | 11% | 10% | 27% | 0% |  |
| BNBUSDT | 11% | 11% | 27% | 0% |  |
| UNIUSDT | 11% | 10% | 27% | 0% |  |
| LTCUSDT | 11% | 10% | 25% | 0% |  |
| ADAUSDT | 10% | 10% | 26% | 0% |  |
| FILUSDT | 10% | 9% | 23% | 0% |  |
| BTCUSDT | 10% | 10% | 25% | 0% |  |
| INJUSDT | 10% | 9% | 24% | 0% |  |
| AAVEUSDT | 9% | 9% | 25% | 0% |  |
| WIFUSDT | 8% | 8% | 21% | 0% |  |
