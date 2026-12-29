# Fast scouts (15-minute candles, 4-hour horizon) — forward record

Updated 2026-12-29 07:01 UTC. Predictions so far: 7931; scored (horizon passed): 7811. Current models trained to 2026-11-03; historical rows may use earlier models. Every prediction is written before its outcome is known. Information only: no bot trades these.


Prospective paper markouts: prospective_fastup_summary.json (separate hashed model cohorts; no real fills).
| Scout | forward AUC | flagged calls | hit rate when flagged | base rate | paper P&L of flags after costs |
|---|---|---|---|---|---|
| UpScout | 0.573 | 207 | 19.8% | 11.0% | -38 bp/trade |
| DownScout | 0.678 | 117 | 42.7% | 16.8% | -15 bp/trade |

Skill is real only if forward AUC stays above 0.55 and flagged hit rates stay above the base rate over hundreds of scored calls (history: UpScout AUC 0.61, DownScout 0.57 in 2025–26).

## What it said, and what came

| Scout | it said | it came | scored |
|---|---|---|---|
| UpScout | up to 10% | 8.2% | 3345 |
| UpScout | 10% to 20% | 12.5% | 3969 |
| UpScout | 20% to 30% | 18.9% | 428 |
| DownScout | up to 10% | 9.7% | 3212 |
| DownScout | 10% to 20% | 18.6% | 3900 |
| DownScout | 20% to 30% | 41.0% | 669 |

## Latest call (2026-12-29T06:45 UTC)

| coin | says up move 4h | says down move 4h | says trend turns up | says trend turns down | flags |
|---|---|---|---|---|---|
| TRXUSDT | 21% | 15% | 0% | 28% |  |
| INJUSDT | 12% | 11% | 0% | 25% |  |
| LINKUSDT | 12% | 12% | 0% | 25% |  |
| NEARUSDT | 12% | 10% | 22% | 0% |  |
| UNIUSDT | 11% | 10% | 27% | 0% |  |
| AAVEUSDT | 11% | 9% | 29% | 0% |  |
| HBARUSDT | 11% | 9% | 0% | 24% |  |
| OPUSDT | 11% | 9% | 24% | 0% |  |
| SEIUSDT | 11% | 9% | 0% | 23% |  |
| SUIUSDT | 11% | 10% | 0% | 26% |  |
| TIAUSDT | 11% | 9% | 22% | 0% |  |
| FILUSDT | 10% | 9% | 21% | 0% |  |
| ETCUSDT | 10% | 11% | 23% | 0% |  |
| ETHUSDT | 10% | 8% | 24% | 0% |  |
| BCHUSDT | 10% | 10% | 23% | 0% |  |
| ARBUSDT | 10% | 8% | 19% | 0% |  |
| XRPUSDT | 9% | 10% | 23% | 0% |  |
| BNBUSDT | 9% | 9% | 17% | 0% |  |
| SOLUSDT | 9% | 8% | 0% | 21% |  |
| XLMUSDT | 9% | 9% | 23% | 0% |  |
| APTUSDT | 9% | 9% | 19% | 0% |  |
| LTCUSDT | 9% | 11% | 23% | 0% |  |
| DOGEUSDT | 9% | 10% | 22% | 0% |  |
| AVAXUSDT | 9% | 9% | 23% | 0% |  |
| BTCUSDT | 9% | 9% | 0% | 20% |  |
| ADAUSDT | 9% | 9% | 21% | 0% |  |
| DOTUSDT | 9% | 11% | 21% | 0% |  |
| 1000PEPEUSDT | 9% | 9% | 22% | 0% |  |
| WIFUSDT | 8% | 10% | 19% | 0% |  |
| ATOMUSDT | 8% | 10% | 21% | 0% |  |
