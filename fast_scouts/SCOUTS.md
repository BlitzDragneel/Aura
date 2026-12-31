# Fast scouts (15-minute candles, 4-hour horizon) — forward record

Updated 2026-12-31 08:01 UTC. Predictions so far: 9611; scored (horizon passed): 9431. Current models trained to 2026-11-03; historical rows may use earlier models. Every prediction is written before its outcome is known. Information only: no bot trades these.


Prospective paper markouts: prospective_fastup_summary.json (separate hashed model cohorts; no real fills).
| Scout | forward AUC | flagged calls | hit rate when flagged | base rate | paper P&L of flags after costs |
|---|---|---|---|---|---|
| UpScout | 0.573 | 210 | 20.0% | 12.8% | -38 bp/trade |
| DownScout | 0.665 | 121 | 41.3% | 16.1% | -18 bp/trade |

Skill is real only if forward AUC stays above 0.55 and flagged hit rates stay above the base rate over hundreds of scored calls (history: UpScout AUC 0.61, DownScout 0.57 in 2025–26).

## What it said, and what came

| Scout | it said | it came | scored |
|---|---|---|---|
| UpScout | up to 10% | 9.0% | 3633 |
| UpScout | 10% to 20% | 14.7% | 5257 |
| UpScout | 20% to 30% | 19.5% | 472 |
| DownScout | up to 10% | 9.9% | 3571 |
| DownScout | 10% to 20% | 17.3% | 5088 |
| DownScout | 20% to 30% | 38.7% | 742 |

## Latest call (2026-12-31T07:45 UTC)

| coin | says up move 4h | says down move 4h | says trend turns up | says trend turns down | flags |
|---|---|---|---|---|---|
| ATOMUSDT | 18% | 17% | 0% | 30% |  |
| TRXUSDT | 16% | 11% | 31% | 0% |  |
| SEIUSDT | 16% | 13% | 0% | 30% |  |
| BCHUSDT | 14% | 9% | 0% | 26% |  |
| BNBUSDT | 13% | 7% | 27% | 0% |  |
| BTCUSDT | 12% | 7% | 25% | 0% |  |
| INJUSDT | 12% | 10% | 0% | 24% |  |
| LTCUSDT | 12% | 7% | 0% | 23% |  |
| 1000PEPEUSDT | 12% | 10% | 27% | 0% |  |
| ADAUSDT | 11% | 7% | 0% | 20% |  |
| DOGEUSDT | 10% | 8% | 0% | 21% |  |
| SUIUSDT | 10% | 9% | 23% | 0% |  |
| ETHUSDT | 10% | 6% | 23% | 0% |  |
| XRPUSDT | 10% | 8% | 24% | 0% |  |
| XLMUSDT | 10% | 10% | 25% | 0% |  |
| AVAXUSDT | 10% | 7% | 0% | 18% |  |
| ARBUSDT | 10% | 8% | 23% | 0% |  |
| UNIUSDT | 10% | 6% | 20% | 0% |  |
| LINKUSDT | 9% | 7% | 22% | 0% |  |
| FILUSDT | 9% | 8% | 0% | 23% |  |
| SOLUSDT | 9% | 8% | 22% | 0% |  |
| HBARUSDT | 9% | 7% | 24% | 0% |  |
| APTUSDT | 9% | 7% | 21% | 0% |  |
| AAVEUSDT | 9% | 7% | 22% | 0% |  |
| DOTUSDT | 9% | 7% | 19% | 0% |  |
| OPUSDT | 9% | 8% | 21% | 0% |  |
| ETCUSDT | 9% | 7% | 22% | 0% |  |
| NEARUSDT | 8% | 8% | 20% | 0% |  |
| TIAUSDT | 8% | 7% | 0% | 24% |  |
| WIFUSDT | 7% | 7% | 20% | 0% |  |
