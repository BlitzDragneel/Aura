# Fast scouts (15-minute candles, 4-hour horizon) — forward record

Updated 2026-12-29 01:01 UTC. Predictions so far: 7721; scored (horizon passed): 7541. Current models trained to 2026-11-03; historical rows may use earlier models. Every prediction is written before its outcome is known. Information only: no bot trades these.


Prospective paper markouts: prospective_fastup_summary.json (separate hashed model cohorts; no real fills).
| Scout | forward AUC | flagged calls | hit rate when flagged | base rate | paper P&L of flags after costs |
|---|---|---|---|---|---|
| UpScout | 0.570 | 206 | 19.9% | 10.4% | -39 bp/trade |
| DownScout | 0.683 | 117 | 42.7% | 17.1% | -15 bp/trade |

Skill is real only if forward AUC stays above 0.55 and flagged hit rates stay above the base rate over hundreds of scored calls (history: UpScout AUC 0.61, DownScout 0.57 in 2025–26).

## What it said, and what came

| Scout | it said | it came | scored |
|---|---|---|---|
| UpScout | up to 10% | 8.3% | 3330 |
| UpScout | 10% to 20% | 11.4% | 3717 |
| UpScout | 20% to 30% | 19.1% | 425 |
| DownScout | up to 10% | 9.7% | 3208 |
| DownScout | 10% to 20% | 19.3% | 3635 |
| DownScout | 20% to 30% | 41.0% | 668 |

## Latest call (2026-12-29T00:45 UTC)

| coin | says up move 4h | says down move 4h | says trend turns up | says trend turns down | flags |
|---|---|---|---|---|---|
| DOTUSDT | 15% | 14% | 0% | 29% |  |
| TRXUSDT | 15% | 14% | 30% | 0% |  |
| APTUSDT | 14% | 13% | 0% | 26% |  |
| BCHUSDT | 14% | 16% | 0% | 32% |  |
| UNIUSDT | 14% | 13% | 0% | 29% |  |
| ATOMUSDT | 14% | 13% | 0% | 25% |  |
| AAVEUSDT | 13% | 15% | 0% | 30% |  |
| XLMUSDT | 13% | 15% | 0% | 30% |  |
| ETCUSDT | 13% | 13% | 0% | 25% |  |
| AVAXUSDT | 12% | 15% | 0% | 27% |  |
| OPUSDT | 12% | 12% | 0% | 25% |  |
| FILUSDT | 12% | 13% | 0% | 26% |  |
| SEIUSDT | 12% | 12% | 0% | 26% |  |
| WIFUSDT | 12% | 14% | 0% | 26% |  |
| LINKUSDT | 12% | 13% | 0% | 26% |  |
| INJUSDT | 12% | 12% | 0% | 25% |  |
| ADAUSDT | 11% | 12% | 0% | 25% |  |
| ARBUSDT | 11% | 10% | 0% | 23% |  |
| BNBUSDT | 11% | 11% | 0% | 24% |  |
| NEARUSDT | 11% | 10% | 0% | 24% |  |
| SUIUSDT | 11% | 12% | 0% | 25% |  |
| TIAUSDT | 11% | 10% | 0% | 24% |  |
| DOGEUSDT | 11% | 12% | 0% | 24% |  |
| LTCUSDT | 10% | 12% | 0% | 25% |  |
| HBARUSDT | 10% | 12% | 0% | 25% |  |
| XRPUSDT | 10% | 12% | 0% | 24% |  |
| SOLUSDT | 10% | 9% | 0% | 24% |  |
| ETHUSDT | 10% | 9% | 0% | 22% |  |
| BTCUSDT | 9% | 9% | 0% | 22% |  |
| 1000PEPEUSDT | 8% | 12% | 0% | 24% |  |
