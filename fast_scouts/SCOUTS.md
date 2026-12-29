# Fast scouts (15-minute candles, 4-hour horizon) — forward record

Updated 2026-12-29 06:50 UTC. Predictions so far: 7901; scored (horizon passed): 7781. Current models trained to 2026-11-03; historical rows may use earlier models. Every prediction is written before its outcome is known. Information only: no bot trades these.


Prospective paper markouts: prospective_fastup_summary.json (separate hashed model cohorts; no real fills).
| Scout | forward AUC | flagged calls | hit rate when flagged | base rate | paper P&L of flags after costs |
|---|---|---|---|---|---|
| UpScout | 0.573 | 207 | 19.8% | 11.0% | -38 bp/trade |
| DownScout | 0.678 | 117 | 42.7% | 16.9% | -15 bp/trade |

Skill is real only if forward AUC stays above 0.55 and flagged hit rates stay above the base rate over hundreds of scored calls (history: UpScout AUC 0.61, DownScout 0.57 in 2025–26).

## What it said, and what came

| Scout | it said | it came | scored |
|---|---|---|---|
| UpScout | up to 10% | 8.2% | 3342 |
| UpScout | 10% to 20% | 12.5% | 3942 |
| UpScout | 20% to 30% | 18.9% | 428 |
| DownScout | up to 10% | 9.7% | 3212 |
| DownScout | 10% to 20% | 18.8% | 3870 |
| DownScout | 20% to 30% | 41.0% | 669 |

## Latest call (2026-12-29T06:30 UTC)

| coin | says up move 4h | says down move 4h | says trend turns up | says trend turns down | flags |
|---|---|---|---|---|---|
| TRXUSDT | 19% | 14% | 0% | 28% |  |
| OPUSDT | 13% | 10% | 0% | 24% |  |
| AAVEUSDT | 12% | 10% | 29% | 0% |  |
| INJUSDT | 12% | 10% | 0% | 25% |  |
| SEIUSDT | 12% | 10% | 0% | 26% |  |
| NEARUSDT | 12% | 10% | 0% | 23% |  |
| BCHUSDT | 12% | 11% | 23% | 0% |  |
| UNIUSDT | 11% | 10% | 0% | 26% |  |
| HBARUSDT | 11% | 9% | 0% | 24% |  |
| SUIUSDT | 11% | 10% | 0% | 24% |  |
| LINKUSDT | 11% | 10% | 0% | 25% |  |
| FILUSDT | 10% | 9% | 0% | 25% |  |
| WIFUSDT | 10% | 11% | 0% | 25% |  |
| BNBUSDT | 10% | 10% | 0% | 26% |  |
| ETCUSDT | 10% | 11% | 22% | 0% |  |
| ARBUSDT | 10% | 8% | 0% | 24% |  |
| XLMUSDT | 10% | 9% | 20% | 0% |  |
| TIAUSDT | 10% | 9% | 22% | 0% |  |
| SOLUSDT | 10% | 8% | 0% | 22% |  |
| APTUSDT | 10% | 9% | 0% | 24% |  |
| ADAUSDT | 9% | 10% | 22% | 0% |  |
| ATOMUSDT | 9% | 10% | 22% | 0% |  |
| ETHUSDT | 9% | 8% | 0% | 19% |  |
| LTCUSDT | 9% | 11% | 21% | 0% |  |
| XRPUSDT | 9% | 10% | 22% | 0% |  |
| DOTUSDT | 9% | 10% | 0% | 24% |  |
| 1000PEPEUSDT | 9% | 9% | 0% | 24% |  |
| AVAXUSDT | 9% | 9% | 0% | 20% |  |
| BTCUSDT | 9% | 8% | 0% | 22% |  |
| DOGEUSDT | 8% | 9% | 0% | 23% |  |
