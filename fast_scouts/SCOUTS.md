# Fast scouts (15-minute candles, 4-hour horizon) — forward record

Updated 2026-12-31 21:01 UTC. Predictions so far: 10031; scored (horizon passed): 9881. Current models trained to 2026-11-03; historical rows may use earlier models. Every prediction is written before its outcome is known. Information only: no bot trades these.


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

## Latest call (2026-12-31T20:45 UTC)

| coin | says up move 4h | says down move 4h | says trend turns up | says trend turns down | flags |
|---|---|---|---|---|---|
| TRXUSDT | 11% | 10% | 0% | 20% |  |
| XLMUSDT | 8% | 10% | 0% | 22% |  |
| AVAXUSDT | 7% | 8% | 0% | 20% |  |
| ADAUSDT | 7% | 9% | 30% | 0% |  |
| FILUSDT | 7% | 9% | 0% | 22% |  |
| ATOMUSDT | 7% | 7% | 0% | 19% |  |
| SUIUSDT | 7% | 7% | 0% | 21% |  |
| XRPUSDT | 7% | 9% | 0% | 20% |  |
| BNBUSDT | 6% | 9% | 28% | 0% |  |
| LTCUSDT | 6% | 8% | 26% | 0% |  |
| HBARUSDT | 6% | 8% | 0% | 17% |  |
| ETCUSDT | 6% | 8% | 29% | 0% |  |
| ARBUSDT | 6% | 8% | 0% | 21% |  |
| LINKUSDT | 6% | 8% | 0% | 19% |  |
| DOTUSDT | 6% | 7% | 0% | 16% |  |
| BCHUSDT | 6% | 8% | 0% | 21% |  |
| DOGEUSDT | 6% | 7% | 26% | 0% |  |
| WIFUSDT | 5% | 6% | 0% | 19% |  |
| AAVEUSDT | 5% | 7% | 0% | 20% |  |
| SOLUSDT | 5% | 7% | 0% | 18% |  |
| ETHUSDT | 5% | 8% | 0% | 18% |  |
| APTUSDT | 5% | 7% | 0% | 19% |  |
| NEARUSDT | 5% | 6% | 21% | 0% |  |
| INJUSDT | 5% | 7% | 0% | 15% |  |
| 1000PEPEUSDT | 5% | 7% | 27% | 0% |  |
| TIAUSDT | 5% | 7% | 0% | 19% |  |
| BTCUSDT | 5% | 8% | 0% | 18% |  |
| SEIUSDT | 5% | 7% | 0% | 19% |  |
| UNIUSDT | 5% | 6% | 25% | 0% |  |
| OPUSDT | 5% | 6% | 0% | 18% |  |
