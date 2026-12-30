# Fast scouts (15-minute candles, 4-hour horizon) — forward record

Updated 2026-12-30 07:01 UTC. Predictions so far: 8771; scored (horizon passed): 8591. Current models trained to 2026-11-03; historical rows may use earlier models. Every prediction is written before its outcome is known. Information only: no bot trades these.


Prospective paper markouts: prospective_fastup_summary.json (separate hashed model cohorts; no real fills).
| Scout | forward AUC | flagged calls | hit rate when flagged | base rate | paper P&L of flags after costs |
|---|---|---|---|---|---|
| UpScout | 0.566 | 209 | 19.6% | 10.5% | -39 bp/trade |
| DownScout | 0.663 | 117 | 42.7% | 16.3% | -15 bp/trade |

Skill is real only if forward AUC stays above 0.55 and flagged hit rates stay above the base rate over hundreds of scored calls (history: UpScout AUC 0.61, DownScout 0.57 in 2025–26).

## What it said, and what came

| Scout | it said | it came | scored |
|---|---|---|---|
| UpScout | up to 10% | 8.3% | 3546 |
| UpScout | 10% to 20% | 11.4% | 4537 |
| UpScout | 20% to 30% | 19.1% | 439 |
| DownScout | up to 10% | 10.1% | 3351 |
| DownScout | 10% to 20% | 17.4% | 4516 |
| DownScout | 20% to 30% | 39.9% | 694 |

## Latest call (2026-12-30T06:45 UTC)

| coin | says up move 4h | says down move 4h | says trend turns up | says trend turns down | flags |
|---|---|---|---|---|---|
| XLMUSDT | 16% | 13% | 0% | 28% |  |
| ETHUSDT | 14% | 9% | 0% | 23% |  |
| TIAUSDT | 14% | 11% | 0% | 27% |  |
| SOLUSDT | 14% | 9% | 0% | 24% |  |
| BNBUSDT | 14% | 11% | 0% | 24% |  |
| BTCUSDT | 14% | 10% | 0% | 23% |  |
| WIFUSDT | 14% | 11% | 0% | 27% |  |
| 1000PEPEUSDT | 14% | 9% | 0% | 23% |  |
| DOTUSDT | 14% | 9% | 0% | 22% |  |
| XRPUSDT | 13% | 11% | 0% | 24% |  |
| FILUSDT | 13% | 9% | 0% | 26% |  |
| ADAUSDT | 13% | 9% | 0% | 23% |  |
| SUIUSDT | 13% | 10% | 0% | 24% |  |
| ETCUSDT | 13% | 11% | 0% | 25% |  |
| LINKUSDT | 13% | 11% | 0% | 26% |  |
| AVAXUSDT | 13% | 10% | 0% | 24% |  |
| BCHUSDT | 13% | 10% | 0% | 24% |  |
| DOGEUSDT | 13% | 10% | 0% | 24% |  |
| NEARUSDT | 13% | 11% | 0% | 28% |  |
| SEIUSDT | 12% | 11% | 0% | 24% |  |
| HBARUSDT | 12% | 11% | 0% | 25% |  |
| INJUSDT | 12% | 8% | 0% | 22% |  |
| ATOMUSDT | 12% | 10% | 0% | 24% |  |
| APTUSDT | 11% | 8% | 0% | 23% |  |
| OPUSDT | 11% | 10% | 0% | 24% |  |
| ARBUSDT | 11% | 10% | 0% | 24% |  |
| UNIUSDT | 10% | 9% | 0% | 24% |  |
| TRXUSDT | 10% | 8% | 24% | 0% |  |
| LTCUSDT | 10% | 10% | 0% | 23% |  |
| AAVEUSDT | 9% | 10% | 0% | 25% |  |
