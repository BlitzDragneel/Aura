# Fast scouts (15-minute candles, 4-hour horizon) — forward record

Updated 2027-01-01 00:01 UTC. Predictions so far: 10151; scored (horizon passed): 9971. Current models trained to 2026-11-03; historical rows may use earlier models. Every prediction is written before its outcome is known. Information only: no bot trades these.


Prospective paper markouts: prospective_fastup_summary.json (separate hashed model cohorts; no real fills).
| Scout | forward AUC | flagged calls | hit rate when flagged | base rate | paper P&L of flags after costs |
|---|---|---|---|---|---|
| UpScout | 0.573 | 210 | 20.0% | 12.2% | -38 bp/trade |
| DownScout | 0.676 | 122 | 41.0% | 17.0% | -18 bp/trade |

Skill is real only if forward AUC stays above 0.55 and flagged hit rates stay above the base rate over hundreds of scored calls (history: UpScout AUC 0.61, DownScout 0.57 in 2025–26).

## What it said, and what came

| Scout | it said | it came | scored |
|---|---|---|---|
| UpScout | up to 10% | 8.8% | 3788 |
| UpScout | 10% to 20% | 13.9% | 5638 |
| UpScout | 20% to 30% | 19.3% | 476 |
| DownScout | up to 10% | 9.8% | 3828 |
| DownScout | 10% to 20% | 18.9% | 5348 |
| DownScout | 20% to 30% | 39.7% | 765 |

## Latest call (2026-12-31T23:45 UTC)

| coin | says up move 4h | says down move 4h | says trend turns up | says trend turns down | flags |
|---|---|---|---|---|---|
| TRXUSDT | 12% | 11% | 29% | 0% |  |
| XLMUSDT | 11% | 12% | 29% | 0% |  |
| FILUSDT | 10% | 13% | 0% | 32% |  |
| SOLUSDT | 10% | 12% | 0% | 25% |  |
| INJUSDT | 10% | 11% | 0% | 29% |  |
| BNBUSDT | 9% | 12% | 0% | 30% |  |
| ETHUSDT | 9% | 13% | 0% | 30% |  |
| SUIUSDT | 9% | 11% | 0% | 27% |  |
| SEIUSDT | 9% | 9% | 0% | 27% |  |
| ATOMUSDT | 9% | 9% | 21% | 0% |  |
| TIAUSDT | 9% | 12% | 0% | 32% |  |
| BTCUSDT | 8% | 12% | 0% | 30% |  |
| AAVEUSDT | 8% | 11% | 0% | 31% |  |
| XRPUSDT | 8% | 11% | 0% | 26% |  |
| WIFUSDT | 8% | 12% | 0% | 28% |  |
| BCHUSDT | 8% | 11% | 0% | 28% |  |
| AVAXUSDT | 8% | 10% | 0% | 26% |  |
| HBARUSDT | 8% | 10% | 0% | 29% |  |
| LINKUSDT | 8% | 10% | 0% | 29% |  |
| LTCUSDT | 8% | 11% | 0% | 31% |  |
| ETCUSDT | 8% | 10% | 0% | 29% |  |
| ADAUSDT | 8% | 11% | 0% | 29% |  |
| UNIUSDT | 8% | 11% | 0% | 28% |  |
| DOGEUSDT | 8% | 12% | 0% | 30% |  |
| APTUSDT | 8% | 10% | 0% | 28% |  |
| DOTUSDT | 8% | 9% | 0% | 27% |  |
| 1000PEPEUSDT | 7% | 9% | 0% | 26% |  |
| ARBUSDT | 7% | 9% | 0% | 29% |  |
| NEARUSDT | 7% | 9% | 0% | 26% |  |
| OPUSDT | 6% | 7% | 0% | 28% |  |
