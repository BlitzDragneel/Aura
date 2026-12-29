# Fast scouts (15-minute candles, 4-hour horizon) — forward record

Updated 2026-12-29 21:01 UTC. Predictions so far: 8411; scored (horizon passed): 8231. Current models trained to 2026-11-03; historical rows may use earlier models. Every prediction is written before its outcome is known. Information only: no bot trades these.


Prospective paper markouts: prospective_fastup_summary.json (separate hashed model cohorts; no real fills).
| Scout | forward AUC | flagged calls | hit rate when flagged | base rate | paper P&L of flags after costs |
|---|---|---|---|---|---|
| UpScout | 0.570 | 208 | 19.7% | 10.6% | -38 bp/trade |
| DownScout | 0.663 | 117 | 42.7% | 16.9% | -15 bp/trade |

Skill is real only if forward AUC stays above 0.55 and flagged hit rates stay above the base rate over hundreds of scored calls (history: UpScout AUC 0.61, DownScout 0.57 in 2025–26).

## What it said, and what came

| Scout | it said | it came | scored |
|---|---|---|---|
| UpScout | up to 10% | 8.0% | 3430 |
| UpScout | 10% to 20% | 11.7% | 4298 |
| UpScout | 20% to 30% | 18.9% | 434 |
| DownScout | up to 10% | 10.3% | 3286 |
| DownScout | 10% to 20% | 18.4% | 4224 |
| DownScout | 20% to 30% | 39.8% | 691 |

## Latest call (2026-12-29T20:45 UTC)

| coin | says up move 4h | says down move 4h | says trend turns up | says trend turns down | flags |
|---|---|---|---|---|---|
| WIFUSDT | 18% | 15% | 0% | 29% |  |
| XRPUSDT | 14% | 12% | 28% | 0% |  |
| TRXUSDT | 14% | 9% | 0% | 23% |  |
| FILUSDT | 12% | 9% | 30% | 0% |  |
| NEARUSDT | 12% | 11% | 28% | 0% |  |
| ATOMUSDT | 12% | 10% | 28% | 0% |  |
| INJUSDT | 11% | 10% | 27% | 0% |  |
| ARBUSDT | 11% | 9% | 33% | 0% |  |
| AAVEUSDT | 11% | 9% | 30% | 0% |  |
| APTUSDT | 11% | 10% | 27% | 0% |  |
| AVAXUSDT | 10% | 10% | 30% | 0% |  |
| LTCUSDT | 10% | 10% | 29% | 0% |  |
| TIAUSDT | 10% | 9% | 28% | 0% |  |
| XLMUSDT | 10% | 10% | 20% | 0% |  |
| LINKUSDT | 10% | 10% | 29% | 0% |  |
| BCHUSDT | 10% | 9% | 28% | 0% |  |
| ETCUSDT | 10% | 10% | 27% | 0% |  |
| 1000PEPEUSDT | 10% | 9% | 24% | 0% |  |
| SOLUSDT | 10% | 10% | 25% | 0% |  |
| ADAUSDT | 10% | 9% | 26% | 0% |  |
| BNBUSDT | 10% | 9% | 20% | 0% |  |
| SEIUSDT | 9% | 9% | 27% | 0% |  |
| SUIUSDT | 9% | 9% | 25% | 0% |  |
| DOTUSDT | 9% | 9% | 26% | 0% |  |
| HBARUSDT | 9% | 9% | 25% | 0% |  |
| DOGEUSDT | 9% | 9% | 19% | 0% |  |
| OPUSDT | 9% | 9% | 25% | 0% |  |
| ETHUSDT | 8% | 10% | 23% | 0% |  |
| BTCUSDT | 8% | 10% | 23% | 0% |  |
| UNIUSDT | 7% | 8% | 22% | 0% |  |
