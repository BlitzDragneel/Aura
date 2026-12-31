# Fast scouts (15-minute candles, 4-hour horizon) — forward record

Updated 2026-12-31 19:03 UTC. Predictions so far: 9971; scored (horizon passed): 9821. Current models trained to 2026-11-03; historical rows may use earlier models. Every prediction is written before its outcome is known. Information only: no bot trades these.


Prospective paper markouts: prospective_fastup_summary.json (separate hashed model cohorts; no real fills).
| Scout | forward AUC | flagged calls | hit rate when flagged | base rate | paper P&L of flags after costs |
|---|---|---|---|---|---|
| UpScout | 0.572 | 210 | 20.0% | 12.4% | -38 bp/trade |
| DownScout | 0.675 | 122 | 41.0% | 17.2% | -18 bp/trade |

Skill is real only if forward AUC stays above 0.55 and flagged hit rates stay above the base rate over hundreds of scored calls (history: UpScout AUC 0.61, DownScout 0.57 in 2025–26).

## What it said, and what came

| Scout | it said | it came | scored |
|---|---|---|---|
| UpScout | up to 10% | 8.9% | 3719 |
| UpScout | 10% to 20% | 14.1% | 5557 |
| UpScout | 20% to 30% | 19.3% | 476 |
| DownScout | up to 10% | 10.0% | 3756 |
| DownScout | 10% to 20% | 19.1% | 5271 |
| DownScout | 20% to 30% | 39.8% | 764 |

## Latest call (2026-12-31T18:45 UTC)

| coin | says up move 4h | says down move 4h | says trend turns up | says trend turns down | flags |
|---|---|---|---|---|---|
| TRXUSDT | 14% | 11% | 33% | 0% |  |
| ETCUSDT | 13% | 10% | 34% | 0% |  |
| ADAUSDT | 11% | 9% | 33% | 0% |  |
| LTCUSDT | 10% | 10% | 29% | 0% |  |
| BNBUSDT | 9% | 9% | 29% | 0% |  |
| HBARUSDT | 9% | 9% | 28% | 0% |  |
| AVAXUSDT | 9% | 10% | 27% | 0% |  |
| APTUSDT | 8% | 9% | 29% | 0% |  |
| FILUSDT | 8% | 9% | 24% | 0% |  |
| ATOMUSDT | 8% | 9% | 26% | 0% |  |
| DOGEUSDT | 8% | 9% | 28% | 0% |  |
| DOTUSDT | 8% | 9% | 28% | 0% |  |
| SEIUSDT | 8% | 8% | 27% | 0% |  |
| SOLUSDT | 8% | 9% | 29% | 0% |  |
| XLMUSDT | 7% | 10% | 25% | 0% |  |
| BTCUSDT | 7% | 9% | 27% | 0% |  |
| XRPUSDT | 7% | 9% | 26% | 0% |  |
| TIAUSDT | 7% | 8% | 26% | 0% |  |
| SUIUSDT | 7% | 9% | 26% | 0% |  |
| OPUSDT | 7% | 8% | 26% | 0% |  |
| LINKUSDT | 7% | 9% | 26% | 0% |  |
| ETHUSDT | 7% | 9% | 29% | 0% |  |
| NEARUSDT | 7% | 8% | 24% | 0% |  |
| AAVEUSDT | 7% | 8% | 26% | 0% |  |
| INJUSDT | 7% | 8% | 25% | 0% |  |
| ARBUSDT | 7% | 9% | 26% | 0% |  |
| 1000PEPEUSDT | 7% | 8% | 27% | 0% |  |
| BCHUSDT | 7% | 10% | 23% | 0% |  |
| UNIUSDT | 7% | 8% | 25% | 0% |  |
| WIFUSDT | 6% | 8% | 23% | 0% |  |
