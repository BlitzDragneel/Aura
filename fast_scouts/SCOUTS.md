# Fast scouts (15-minute candles, 4-hour horizon) — forward record

Updated 2026-12-31 09:01 UTC. Predictions so far: 9641; scored (horizon passed): 9491. Current models trained to 2026-11-03; historical rows may use earlier models. Every prediction is written before its outcome is known. Information only: no bot trades these.


Prospective paper markouts: prospective_fastup_summary.json (separate hashed model cohorts; no real fills).
| Scout | forward AUC | flagged calls | hit rate when flagged | base rate | paper P&L of flags after costs |
|---|---|---|---|---|---|
| UpScout | 0.574 | 210 | 20.0% | 12.7% | -38 bp/trade |
| DownScout | 0.665 | 121 | 41.3% | 16.1% | -18 bp/trade |

Skill is real only if forward AUC stays above 0.55 and flagged hit rates stay above the base rate over hundreds of scored calls (history: UpScout AUC 0.61, DownScout 0.57 in 2025–26).

## What it said, and what came

| Scout | it said | it came | scored |
|---|---|---|---|
| UpScout | up to 10% | 9.0% | 3641 |
| UpScout | 10% to 20% | 14.7% | 5308 |
| UpScout | 20% to 30% | 19.5% | 473 |
| DownScout | up to 10% | 9.9% | 3631 |
| DownScout | 10% to 20% | 17.3% | 5088 |
| DownScout | 20% to 30% | 38.7% | 742 |

## Latest call (2026-12-31T08:45 UTC)

| coin | says up move 4h | says down move 4h | says trend turns up | says trend turns down | flags |
|---|---|---|---|---|---|
| ATOMUSDT | 22% | 20% | 0% | 34% |  |
| BCHUSDT | 15% | 12% | 0% | 29% |  |
| SEIUSDT | 14% | 12% | 0% | 31% |  |
| TRXUSDT | 14% | 12% | 27% | 0% |  |
| BNBUSDT | 13% | 7% | 25% | 0% |  |
| INJUSDT | 12% | 9% | 0% | 24% |  |
| LTCUSDT | 12% | 8% | 0% | 25% |  |
| ETHUSDT | 12% | 8% | 24% | 0% |  |
| BTCUSDT | 12% | 7% | 23% | 0% |  |
| XRPUSDT | 11% | 8% | 23% | 0% |  |
| ADAUSDT | 10% | 9% | 0% | 26% |  |
| DOGEUSDT | 10% | 8% | 0% | 21% |  |
| SUIUSDT | 10% | 7% | 24% | 0% |  |
| SOLUSDT | 10% | 9% | 21% | 0% |  |
| FILUSDT | 10% | 8% | 20% | 0% |  |
| AVAXUSDT | 10% | 8% | 21% | 0% |  |
| HBARUSDT | 10% | 8% | 24% | 0% |  |
| LINKUSDT | 10% | 8% | 21% | 0% |  |
| DOTUSDT | 10% | 8% | 19% | 0% |  |
| TIAUSDT | 9% | 8% | 19% | 0% |  |
| ARBUSDT | 9% | 8% | 22% | 0% |  |
| ETCUSDT | 9% | 8% | 0% | 22% |  |
| 1000PEPEUSDT | 9% | 8% | 20% | 0% |  |
| OPUSDT | 9% | 8% | 20% | 0% |  |
| APTUSDT | 8% | 8% | 20% | 0% |  |
| AAVEUSDT | 8% | 7% | 21% | 0% |  |
| XLMUSDT | 8% | 11% | 22% | 0% |  |
| NEARUSDT | 8% | 7% | 22% | 0% |  |
| UNIUSDT | 8% | 7% | 17% | 0% |  |
| WIFUSDT | 7% | 6% | 16% | 0% |  |
