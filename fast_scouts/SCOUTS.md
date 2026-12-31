# Fast scouts (15-minute candles, 4-hour horizon) — forward record

Updated 2026-12-31 20:01 UTC. Predictions so far: 10001; scored (horizon passed): 9851. Current models trained to 2026-11-03; historical rows may use earlier models. Every prediction is written before its outcome is known. Information only: no bot trades these.


Prospective paper markouts: prospective_fastup_summary.json (separate hashed model cohorts; no real fills).
| Scout | forward AUC | flagged calls | hit rate when flagged | base rate | paper P&L of flags after costs |
|---|---|---|---|---|---|
| UpScout | 0.571 | 210 | 20.0% | 12.3% | -38 bp/trade |
| DownScout | 0.674 | 122 | 41.0% | 17.2% | -18 bp/trade |

Skill is real only if forward AUC stays above 0.55 and flagged hit rates stay above the base rate over hundreds of scored calls (history: UpScout AUC 0.61, DownScout 0.57 in 2025–26).

## What it said, and what came

| Scout | it said | it came | scored |
|---|---|---|---|
| UpScout | up to 10% | 8.9% | 3719 |
| UpScout | 10% to 20% | 14.0% | 5587 |
| UpScout | 20% to 30% | 19.3% | 476 |
| DownScout | up to 10% | 10.0% | 3756 |
| DownScout | 10% to 20% | 19.0% | 5300 |
| DownScout | 20% to 30% | 39.7% | 765 |

## Latest call (2026-12-31T19:45 UTC)

| coin | says up move 4h | says down move 4h | says trend turns up | says trend turns down | flags |
|---|---|---|---|---|---|
| TRXUSDT | 10% | 9% | 0% | 20% |  |
| ATOMUSDT | 8% | 8% | 25% | 0% |  |
| FILUSDT | 8% | 8% | 0% | 19% |  |
| LTCUSDT | 7% | 8% | 26% | 0% |  |
| ETCUSDT | 7% | 8% | 29% | 0% |  |
| ADAUSDT | 7% | 8% | 25% | 0% |  |
| BNBUSDT | 7% | 8% | 24% | 0% |  |
| XRPUSDT | 6% | 8% | 23% | 0% |  |
| NEARUSDT | 6% | 6% | 25% | 0% |  |
| XLMUSDT | 6% | 8% | 0% | 19% |  |
| WIFUSDT | 6% | 7% | 0% | 16% |  |
| AVAXUSDT | 6% | 8% | 0% | 17% |  |
| ARBUSDT | 6% | 7% | 0% | 18% |  |
| SUIUSDT | 6% | 7% | 0% | 17% |  |
| TIAUSDT | 6% | 7% | 27% | 0% |  |
| LINKUSDT | 6% | 7% | 22% | 0% |  |
| APTUSDT | 6% | 7% | 26% | 0% |  |
| HBARUSDT | 6% | 7% | 25% | 0% |  |
| DOTUSDT | 6% | 7% | 26% | 0% |  |
| BCHUSDT | 6% | 8% | 0% | 16% |  |
| ETHUSDT | 6% | 8% | 20% | 0% |  |
| SOLUSDT | 6% | 7% | 22% | 0% |  |
| AAVEUSDT | 6% | 7% | 22% | 0% |  |
| BTCUSDT | 5% | 8% | 21% | 0% |  |
| DOGEUSDT | 5% | 7% | 24% | 0% |  |
| INJUSDT | 5% | 7% | 25% | 0% |  |
| SEIUSDT | 5% | 7% | 25% | 0% |  |
| UNIUSDT | 5% | 7% | 23% | 0% |  |
| OPUSDT | 5% | 6% | 23% | 0% |  |
| 1000PEPEUSDT | 5% | 6% | 23% | 0% |  |
