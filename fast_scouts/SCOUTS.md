# Fast scouts (15-minute candles, 4-hour horizon) — forward record

Updated 2026-12-31 02:01 UTC. Predictions so far: 9401; scored (horizon passed): 9251. Current models trained to 2026-11-03; historical rows may use earlier models. Every prediction is written before its outcome is known. Information only: no bot trades these.


Prospective paper markouts: prospective_fastup_summary.json (separate hashed model cohorts; no real fills).
| Scout | forward AUC | flagged calls | hit rate when flagged | base rate | paper P&L of flags after costs |
|---|---|---|---|---|---|
| UpScout | 0.564 | 210 | 20.0% | 12.4% | -38 bp/trade |
| DownScout | 0.665 | 121 | 41.3% | 16.2% | -18 bp/trade |

Skill is real only if forward AUC stays above 0.55 and flagged hit rates stay above the base rate over hundreds of scored calls (history: UpScout AUC 0.61, DownScout 0.57 in 2025–26).

## What it said, and what came

| Scout | it said | it came | scored |
|---|---|---|---|
| UpScout | up to 10% | 9.1% | 3604 |
| UpScout | 10% to 20% | 14.1% | 5114 |
| UpScout | 20% to 30% | 18.3% | 464 |
| DownScout | up to 10% | 9.9% | 3469 |
| DownScout | 10% to 20% | 17.3% | 5010 |
| DownScout | 20% to 30% | 38.7% | 742 |

## Latest call (2026-12-31T01:45 UTC)

| coin | says up move 4h | says down move 4h | says trend turns up | says trend turns down | flags |
|---|---|---|---|---|---|
| TRXUSDT | 17% | 7% | 0% | 23% |  |
| 1000PEPEUSDT | 14% | 9% | 0% | 23% |  |
| BNBUSDT | 14% | 7% | 0% | 22% |  |
| BTCUSDT | 14% | 7% | 0% | 22% |  |
| ETHUSDT | 14% | 8% | 0% | 22% |  |
| ADAUSDT | 13% | 7% | 0% | 22% |  |
| SEIUSDT | 12% | 7% | 0% | 22% |  |
| LTCUSDT | 12% | 8% | 0% | 22% |  |
| XRPUSDT | 12% | 8% | 0% | 23% |  |
| NEARUSDT | 12% | 9% | 0% | 29% |  |
| AVAXUSDT | 12% | 7% | 0% | 22% |  |
| SUIUSDT | 12% | 8% | 0% | 23% |  |
| HBARUSDT | 12% | 8% | 0% | 24% |  |
| SOLUSDT | 12% | 7% | 0% | 22% |  |
| INJUSDT | 12% | 8% | 0% | 23% |  |
| XLMUSDT | 12% | 8% | 0% | 23% |  |
| BCHUSDT | 12% | 6% | 0% | 22% |  |
| AAVEUSDT | 11% | 6% | 0% | 22% |  |
| DOTUSDT | 11% | 7% | 0% | 23% |  |
| ATOMUSDT | 11% | 7% | 0% | 22% |  |
| LINKUSDT | 11% | 7% | 0% | 22% |  |
| ETCUSDT | 11% | 7% | 0% | 22% |  |
| ARBUSDT | 11% | 8% | 0% | 24% |  |
| DOGEUSDT | 11% | 7% | 0% | 22% |  |
| UNIUSDT | 10% | 6% | 0% | 24% |  |
| APTUSDT | 10% | 6% | 0% | 24% |  |
| TIAUSDT | 10% | 7% | 0% | 24% |  |
| OPUSDT | 10% | 5% | 0% | 23% |  |
| FILUSDT | 9% | 7% | 0% | 22% |  |
| WIFUSDT | 7% | 7% | 0% | 26% |  |
