# Fast scouts (15-minute candles, 4-hour horizon) — forward record

Updated 2026-12-31 22:01 UTC. Predictions so far: 10091; scored (horizon passed): 9911. Current models trained to 2026-11-03; historical rows may use earlier models. Every prediction is written before its outcome is known. Information only: no bot trades these.


Prospective paper markouts: prospective_fastup_summary.json (separate hashed model cohorts; no real fills).
| Scout | forward AUC | flagged calls | hit rate when flagged | base rate | paper P&L of flags after costs |
|---|---|---|---|---|---|
| UpScout | 0.571 | 210 | 20.0% | 12.2% | -38 bp/trade |
| DownScout | 0.674 | 122 | 41.0% | 17.1% | -18 bp/trade |

Skill is real only if forward AUC stays above 0.55 and flagged hit rates stay above the base rate over hundreds of scored calls (history: UpScout AUC 0.61, DownScout 0.57 in 2025–26).

## What it said, and what came

| Scout | it said | it came | scored |
|---|---|---|---|
| UpScout | up to 10% | 8.8% | 3731 |
| UpScout | 10% to 20% | 13.9% | 5635 |
| UpScout | 20% to 30% | 19.3% | 476 |
| DownScout | up to 10% | 10.0% | 3772 |
| DownScout | 10% to 20% | 18.9% | 5344 |
| DownScout | 20% to 30% | 39.7% | 765 |

## Latest call (2026-12-31T21:45 UTC)

| coin | says up move 4h | says down move 4h | says trend turns up | says trend turns down | flags |
|---|---|---|---|---|---|
| TRXUSDT | 13% | 11% | 0% | 18% |  |
| FILUSDT | 12% | 10% | 0% | 22% |  |
| XLMUSDT | 11% | 11% | 0% | 25% |  |
| SOLUSDT | 10% | 9% | 0% | 22% |  |
| LTCUSDT | 10% | 10% | 21% | 0% |  |
| INJUSDT | 9% | 9% | 0% | 25% |  |
| ATOMUSDT | 9% | 8% | 0% | 21% |  |
| SUIUSDT | 9% | 9% | 0% | 23% |  |
| SEIUSDT | 9% | 8% | 0% | 24% |  |
| XRPUSDT | 8% | 10% | 0% | 24% |  |
| ADAUSDT | 8% | 9% | 24% | 0% |  |
| BCHUSDT | 8% | 9% | 0% | 23% |  |
| WIFUSDT | 8% | 7% | 0% | 22% |  |
| BNBUSDT | 8% | 9% | 23% | 0% |  |
| DOTUSDT | 8% | 8% | 0% | 23% |  |
| ETHUSDT | 8% | 9% | 0% | 24% |  |
| AAVEUSDT | 8% | 8% | 0% | 23% |  |
| ETCUSDT | 8% | 8% | 0% | 24% |  |
| LINKUSDT | 7% | 8% | 0% | 25% |  |
| TIAUSDT | 7% | 8% | 0% | 22% |  |
| 1000PEPEUSDT | 7% | 7% | 21% | 0% |  |
| BTCUSDT | 7% | 8% | 0% | 21% |  |
| AVAXUSDT | 7% | 9% | 0% | 25% |  |
| DOGEUSDT | 7% | 8% | 22% | 0% |  |
| ARBUSDT | 7% | 8% | 0% | 24% |  |
| HBARUSDT | 7% | 8% | 0% | 24% |  |
| OPUSDT | 7% | 7% | 0% | 22% |  |
| APTUSDT | 7% | 8% | 0% | 25% |  |
| UNIUSDT | 7% | 8% | 0% | 22% |  |
| NEARUSDT | 7% | 7% | 21% | 0% |  |
