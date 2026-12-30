# Fast scouts (15-minute candles, 4-hour horizon) — forward record

Updated 2026-12-30 00:01 UTC. Predictions so far: 8531; scored (horizon passed): 8351. Current models trained to 2026-11-03; historical rows may use earlier models. Every prediction is written before its outcome is known. Information only: no bot trades these.


Prospective paper markouts: prospective_fastup_summary.json (separate hashed model cohorts; no real fills).
| Scout | forward AUC | flagged calls | hit rate when flagged | base rate | paper P&L of flags after costs |
|---|---|---|---|---|---|
| UpScout | 0.569 | 208 | 19.7% | 10.5% | -38 bp/trade |
| DownScout | 0.662 | 117 | 42.7% | 16.7% | -15 bp/trade |

Skill is real only if forward AUC stays above 0.55 and flagged hit rates stay above the base rate over hundreds of scored calls (history: UpScout AUC 0.61, DownScout 0.57 in 2025–26).

## What it said, and what came

| Scout | it said | it came | scored |
|---|---|---|---|
| UpScout | up to 10% | 8.0% | 3439 |
| UpScout | 10% to 20% | 11.5% | 4407 |
| UpScout | 20% to 30% | 19.3% | 436 |
| DownScout | up to 10% | 10.3% | 3304 |
| DownScout | 10% to 20% | 18.0% | 4326 |
| DownScout | 20% to 30% | 39.8% | 691 |

## Latest call (2026-12-29T23:45 UTC)

| coin | says up move 4h | says down move 4h | says trend turns up | says trend turns down | flags |
|---|---|---|---|---|---|
| WIFUSDT | 19% | 16% | 0% | 30% |  |
| TRXUSDT | 14% | 12% | 31% | 0% |  |
| NEARUSDT | 13% | 11% | 0% | 26% |  |
| 1000PEPEUSDT | 12% | 11% | 0% | 24% |  |
| ATOMUSDT | 12% | 12% | 0% | 25% |  |
| DOTUSDT | 12% | 11% | 0% | 23% |  |
| INJUSDT | 12% | 13% | 0% | 26% |  |
| SOLUSDT | 11% | 12% | 0% | 24% |  |
| BNBUSDT | 11% | 12% | 0% | 21% |  |
| APTUSDT | 11% | 11% | 0% | 23% |  |
| FILUSDT | 11% | 10% | 0% | 25% |  |
| XRPUSDT | 11% | 11% | 0% | 23% |  |
| OPUSDT | 11% | 11% | 0% | 24% |  |
| XLMUSDT | 11% | 11% | 0% | 22% |  |
| ADAUSDT | 11% | 11% | 0% | 23% |  |
| SEIUSDT | 10% | 11% | 0% | 23% |  |
| LTCUSDT | 10% | 12% | 27% | 0% |  |
| SUIUSDT | 10% | 13% | 0% | 25% |  |
| ETCUSDT | 10% | 11% | 0% | 23% |  |
| TIAUSDT | 10% | 10% | 0% | 24% |  |
| AVAXUSDT | 10% | 12% | 28% | 0% |  |
| DOGEUSDT | 9% | 11% | 0% | 24% |  |
| BTCUSDT | 9% | 10% | 0% | 24% |  |
| HBARUSDT | 9% | 13% | 0% | 25% |  |
| ETHUSDT | 9% | 11% | 0% | 24% |  |
| UNIUSDT | 9% | 10% | 0% | 26% |  |
| AAVEUSDT | 8% | 11% | 25% | 0% |  |
| BCHUSDT | 8% | 9% | 0% | 23% |  |
| ARBUSDT | 8% | 11% | 0% | 25% |  |
| LINKUSDT | 8% | 10% | 0% | 24% |  |
