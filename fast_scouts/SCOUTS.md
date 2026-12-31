# Fast scouts (15-minute candles, 4-hour horizon) — forward record

Updated 2026-12-31 03:01 UTC. Predictions so far: 9431; scored (horizon passed): 9281. Current models trained to 2026-11-03; historical rows may use earlier models. Every prediction is written before its outcome is known. Information only: no bot trades these.


Prospective paper markouts: prospective_fastup_summary.json (separate hashed model cohorts; no real fills).
| Scout | forward AUC | flagged calls | hit rate when flagged | base rate | paper P&L of flags after costs |
|---|---|---|---|---|---|
| UpScout | 0.567 | 210 | 20.0% | 12.6% | -38 bp/trade |
| DownScout | 0.666 | 121 | 41.3% | 16.2% | -18 bp/trade |

Skill is real only if forward AUC stays above 0.55 and flagged hit rates stay above the base rate over hundreds of scored calls (history: UpScout AUC 0.61, DownScout 0.57 in 2025–26).

## What it said, and what came

| Scout | it said | it came | scored |
|---|---|---|---|
| UpScout | up to 10% | 9.1% | 3605 |
| UpScout | 10% to 20% | 14.6% | 5143 |
| UpScout | 20% to 30% | 18.3% | 464 |
| DownScout | up to 10% | 9.8% | 3480 |
| DownScout | 10% to 20% | 17.3% | 5029 |
| DownScout | 20% to 30% | 38.7% | 742 |

## Latest call (2026-12-31T02:45 UTC)

| coin | says up move 4h | says down move 4h | says trend turns up | says trend turns down | flags |
|---|---|---|---|---|---|
| TRXUSDT | 16% | 9% | 0% | 26% |  |
| BCHUSDT | 14% | 9% | 0% | 26% |  |
| BNBUSDT | 13% | 7% | 0% | 25% |  |
| ETHUSDT | 12% | 8% | 0% | 25% |  |
| BTCUSDT | 12% | 6% | 0% | 23% |  |
| ATOMUSDT | 12% | 10% | 0% | 27% |  |
| 1000PEPEUSDT | 12% | 7% | 0% | 23% |  |
| XLMUSDT | 11% | 10% | 0% | 28% |  |
| SOLUSDT | 11% | 8% | 0% | 25% |  |
| LTCUSDT | 11% | 7% | 0% | 23% |  |
| XRPUSDT | 11% | 7% | 0% | 25% |  |
| NEARUSDT | 10% | 9% | 0% | 28% |  |
| AVAXUSDT | 10% | 6% | 0% | 22% |  |
| APTUSDT | 10% | 9% | 0% | 27% |  |
| ADAUSDT | 10% | 6% | 0% | 22% |  |
| HBARUSDT | 10% | 8% | 0% | 22% |  |
| LINKUSDT | 10% | 6% | 0% | 22% |  |
| AAVEUSDT | 10% | 6% | 0% | 23% |  |
| INJUSDT | 10% | 7% | 0% | 23% |  |
| SEIUSDT | 10% | 6% | 0% | 22% |  |
| DOGEUSDT | 10% | 8% | 0% | 24% |  |
| DOTUSDT | 10% | 7% | 0% | 26% |  |
| ETCUSDT | 10% | 6% | 0% | 22% |  |
| UNIUSDT | 9% | 6% | 0% | 27% |  |
| SUIUSDT | 9% | 7% | 0% | 25% |  |
| TIAUSDT | 9% | 8% | 0% | 28% |  |
| ARBUSDT | 9% | 7% | 0% | 24% |  |
| OPUSDT | 8% | 6% | 0% | 27% |  |
| FILUSDT | 8% | 7% | 0% | 23% |  |
| WIFUSDT | 7% | 8% | 0% | 26% |  |
