# Fast scouts (15-minute candles, 4-hour horizon) — forward record

Updated 2027-01-01 03:01 UTC. Predictions so far: 10271; scored (horizon passed): 10091. Current models trained to 2026-11-03; historical rows may use earlier models. Every prediction is written before its outcome is known. Information only: no bot trades these.


Prospective paper markouts: prospective_fastup_summary.json (separate hashed model cohorts; no real fills).
| Scout | forward AUC | flagged calls | hit rate when flagged | base rate | paper P&L of flags after costs |
|---|---|---|---|---|---|
| UpScout | 0.576 | 210 | 20.0% | 12.1% | -38 bp/trade |
| DownScout | 0.678 | 122 | 41.0% | 16.8% | -18 bp/trade |

Skill is real only if forward AUC stays above 0.55 and flagged hit rates stay above the base rate over hundreds of scored calls (history: UpScout AUC 0.61, DownScout 0.57 in 2025–26).

## What it said, and what came

| Scout | it said | it came | scored |
|---|---|---|---|
| UpScout | up to 10% | 8.5% | 3895 |
| UpScout | 10% to 20% | 13.9% | 5651 |
| UpScout | 20% to 30% | 19.3% | 476 |
| DownScout | up to 10% | 9.6% | 3942 |
| DownScout | 10% to 20% | 18.8% | 5354 |
| DownScout | 20% to 30% | 39.7% | 765 |

## Latest call (2027-01-01T02:45 UTC)

| coin | says up move 4h | says down move 4h | says trend turns up | says trend turns down | flags |
|---|---|---|---|---|---|
| TRXUSDT | 16% | 10% | 31% | 0% |  |
| FILUSDT | 14% | 12% | 27% | 0% |  |
| TIAUSDT | 9% | 10% | 0% | 30% |  |
| BNBUSDT | 9% | 9% | 21% | 0% |  |
| UNIUSDT | 8% | 8% | 19% | 0% |  |
| SOLUSDT | 8% | 8% | 21% | 0% |  |
| SUIUSDT | 7% | 8% | 23% | 0% |  |
| WIFUSDT | 7% | 7% | 0% | 21% |  |
| HBARUSDT | 7% | 8% | 23% | 0% |  |
| ETHUSDT | 7% | 8% | 20% | 0% |  |
| SEIUSDT | 7% | 10% | 0% | 25% |  |
| XLMUSDT | 7% | 7% | 23% | 0% |  |
| AAVEUSDT | 7% | 7% | 22% | 0% |  |
| INJUSDT | 7% | 7% | 24% | 0% |  |
| BTCUSDT | 7% | 7% | 20% | 0% |  |
| AVAXUSDT | 6% | 8% | 20% | 0% |  |
| ETCUSDT | 6% | 7% | 20% | 0% |  |
| BCHUSDT | 6% | 7% | 22% | 0% |  |
| OPUSDT | 6% | 6% | 0% | 21% |  |
| LINKUSDT | 6% | 7% | 20% | 0% |  |
| ADAUSDT | 6% | 8% | 21% | 0% |  |
| DOGEUSDT | 6% | 7% | 19% | 0% |  |
| ATOMUSDT | 6% | 6% | 18% | 0% |  |
| APTUSDT | 6% | 6% | 18% | 0% |  |
| LTCUSDT | 6% | 7% | 21% | 0% |  |
| NEARUSDT | 6% | 6% | 18% | 0% |  |
| XRPUSDT | 6% | 7% | 18% | 0% |  |
| 1000PEPEUSDT | 5% | 5% | 17% | 0% |  |
| DOTUSDT | 5% | 5% | 0% | 19% |  |
| ARBUSDT | 5% | 5% | 19% | 0% |  |
