# Fast scouts (15-minute candles, 4-hour horizon) — forward record

Updated 2027-01-01 09:53 UTC. Predictions so far: 10481; scored (horizon passed): 10301. Current models trained to 2026-11-03; historical rows may use earlier models. Every prediction is written before its outcome is known. Information only: no bot trades these.


Prospective paper markouts: prospective_fastup_summary.json (separate hashed model cohorts; no real fills).
| Scout | forward AUC | flagged calls | hit rate when flagged | base rate | paper P&L of flags after costs |
|---|---|---|---|---|---|
| UpScout | 0.580 | 210 | 20.0% | 11.9% | -38 bp/trade |
| DownScout | 0.683 | 122 | 41.0% | 16.4% | -18 bp/trade |

Skill is real only if forward AUC stays above 0.55 and flagged hit rates stay above the base rate over hundreds of scored calls (history: UpScout AUC 0.61, DownScout 0.57 in 2025–26).

## What it said, and what came

| Scout | it said | it came | scored |
|---|---|---|---|
| UpScout | up to 10% | 8.3% | 4078 |
| UpScout | 10% to 20% | 13.8% | 5678 |
| UpScout | 20% to 30% | 19.3% | 476 |
| DownScout | up to 10% | 9.2% | 4111 |
| DownScout | 10% to 20% | 18.7% | 5395 |
| DownScout | 20% to 30% | 39.7% | 765 |

## Latest call (2027-01-01T09:30 UTC)

| coin | says up move 4h | says down move 4h | says trend turns up | says trend turns down | flags |
|---|---|---|---|---|---|
| TRXUSDT | 25% | 17% | 0% | 34% | UP |
| NEARUSDT | 14% | 14% | 0% | 32% |  |
| TIAUSDT | 14% | 13% | 0% | 30% |  |
| OPUSDT | 11% | 12% | 0% | 28% |  |
| ETHUSDT | 10% | 10% | 0% | 27% |  |
| AAVEUSDT | 10% | 9% | 0% | 27% |  |
| FILUSDT | 10% | 12% | 23% | 0% |  |
| DOTUSDT | 10% | 10% | 0% | 25% |  |
| SEIUSDT | 10% | 9% | 0% | 23% |  |
| APTUSDT | 10% | 10% | 0% | 26% |  |
| UNIUSDT | 9% | 9% | 0% | 26% |  |
| INJUSDT | 9% | 11% | 22% | 0% |  |
| 1000PEPEUSDT | 9% | 10% | 0% | 27% |  |
| ADAUSDT | 9% | 10% | 0% | 28% |  |
| ATOMUSDT | 9% | 10% | 0% | 28% |  |
| BNBUSDT | 9% | 8% | 0% | 23% |  |
| DOGEUSDT | 9% | 10% | 0% | 25% |  |
| ETCUSDT | 8% | 10% | 0% | 24% |  |
| BCHUSDT | 8% | 9% | 0% | 25% |  |
| LTCUSDT | 8% | 9% | 0% | 25% |  |
| XLMUSDT | 8% | 9% | 0% | 26% |  |
| WIFUSDT | 8% | 9% | 0% | 24% |  |
| SUIUSDT | 7% | 8% | 0% | 23% |  |
| AVAXUSDT | 7% | 8% | 0% | 21% |  |
| LINKUSDT | 7% | 8% | 0% | 24% |  |
| XRPUSDT | 7% | 8% | 0% | 23% |  |
| ARBUSDT | 7% | 7% | 0% | 20% |  |
| SOLUSDT | 6% | 7% | 0% | 21% |  |
| HBARUSDT | 6% | 7% | 0% | 22% |  |
| BTCUSDT | 6% | 6% | 0% | 21% |  |
