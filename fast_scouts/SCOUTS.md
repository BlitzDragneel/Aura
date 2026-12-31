# Fast scouts (15-minute candles, 4-hour horizon) — forward record

Updated 2026-12-31 21:18 UTC. Predictions so far: 10061; scored (horizon passed): 9881. Current models trained to 2026-11-03; historical rows may use earlier models. Every prediction is written before its outcome is known. Information only: no bot trades these.


Prospective paper markouts: prospective_fastup_summary.json (separate hashed model cohorts; no real fills).
| Scout | forward AUC | flagged calls | hit rate when flagged | base rate | paper P&L of flags after costs |
|---|---|---|---|---|---|
| UpScout | 0.571 | 210 | 20.0% | 12.3% | -38 bp/trade |
| DownScout | 0.674 | 122 | 41.0% | 17.1% | -18 bp/trade |

Skill is real only if forward AUC stays above 0.55 and flagged hit rates stay above the base rate over hundreds of scored calls (history: UpScout AUC 0.61, DownScout 0.57 in 2025–26).

## What it said, and what came

| Scout | it said | it came | scored |
|---|---|---|---|
| UpScout | up to 10% | 8.9% | 3720 |
| UpScout | 10% to 20% | 13.9% | 5616 |
| UpScout | 20% to 30% | 19.3% | 476 |
| DownScout | up to 10% | 10.0% | 3756 |
| DownScout | 10% to 20% | 18.9% | 5330 |
| DownScout | 20% to 30% | 39.7% | 765 |

## Latest call (2026-12-31T21:00 UTC)

| coin | says up move 4h | says down move 4h | says trend turns up | says trend turns down | flags |
|---|---|---|---|---|---|
| TRXUSDT | 12% | 11% | 0% | 22% |  |
| FILUSDT | 9% | 10% | 0% | 23% |  |
| INJUSDT | 9% | 9% | 0% | 20% |  |
| XLMUSDT | 8% | 10% | 0% | 23% |  |
| BNBUSDT | 8% | 9% | 27% | 0% |  |
| ETCUSDT | 8% | 9% | 28% | 0% |  |
| SOLUSDT | 8% | 8% | 0% | 21% |  |
| ATOMUSDT | 8% | 7% | 0% | 22% |  |
| AVAXUSDT | 7% | 9% | 0% | 23% |  |
| XRPUSDT | 7% | 9% | 0% | 21% |  |
| SUIUSDT | 7% | 8% | 0% | 22% |  |
| ADAUSDT | 7% | 9% | 29% | 0% |  |
| ARBUSDT | 7% | 8% | 0% | 21% |  |
| DOTUSDT | 7% | 8% | 0% | 20% |  |
| AAVEUSDT | 7% | 7% | 0% | 20% |  |
| LINKUSDT | 7% | 8% | 0% | 20% |  |
| BCHUSDT | 7% | 8% | 0% | 24% |  |
| LTCUSDT | 7% | 9% | 24% | 0% |  |
| WIFUSDT | 6% | 7% | 0% | 20% |  |
| HBARUSDT | 6% | 7% | 0% | 18% |  |
| SEIUSDT | 6% | 7% | 0% | 21% |  |
| APTUSDT | 6% | 7% | 0% | 18% |  |
| BTCUSDT | 6% | 7% | 0% | 19% |  |
| 1000PEPEUSDT | 6% | 7% | 25% | 0% |  |
| ETHUSDT | 6% | 7% | 0% | 18% |  |
| DOGEUSDT | 6% | 8% | 25% | 0% |  |
| NEARUSDT | 6% | 6% | 22% | 0% |  |
| UNIUSDT | 6% | 6% | 23% | 0% |  |
| TIAUSDT | 6% | 7% | 0% | 21% |  |
| OPUSDT | 5% | 6% | 0% | 18% |  |
