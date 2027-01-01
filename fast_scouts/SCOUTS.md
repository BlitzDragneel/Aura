# Fast scouts (15-minute candles, 4-hour horizon) — forward record

Updated 2027-01-01 06:01 UTC. Predictions so far: 10361; scored (horizon passed): 10241. Current models trained to 2026-11-03; historical rows may use earlier models. Every prediction is written before its outcome is known. Information only: no bot trades these.


Prospective paper markouts: prospective_fastup_summary.json (separate hashed model cohorts; no real fills).
| Scout | forward AUC | flagged calls | hit rate when flagged | base rate | paper P&L of flags after costs |
|---|---|---|---|---|---|
| UpScout | 0.581 | 210 | 20.0% | 11.9% | -38 bp/trade |
| DownScout | 0.681 | 122 | 41.0% | 16.5% | -18 bp/trade |

Skill is real only if forward AUC stays above 0.55 and flagged hit rates stay above the base rate over hundreds of scored calls (history: UpScout AUC 0.61, DownScout 0.57 in 2025–26).

## What it said, and what came

| Scout | it said | it came | scored |
|---|---|---|---|
| UpScout | up to 10% | 8.3% | 4022 |
| UpScout | 10% to 20% | 13.8% | 5674 |
| UpScout | 20% to 30% | 19.3% | 476 |
| DownScout | up to 10% | 9.3% | 4055 |
| DownScout | 10% to 20% | 18.7% | 5391 |
| DownScout | 20% to 30% | 39.7% | 765 |

## Latest call (2027-01-01T05:45 UTC)

| coin | says up move 4h | says down move 4h | says trend turns up | says trend turns down | flags |
|---|---|---|---|---|---|
| FILUSDT | 11% | 10% | 0% | 20% |  |
| TRXUSDT | 10% | 9% | 22% | 0% |  |
| TIAUSDT | 9% | 10% | 0% | 28% |  |
| BNBUSDT | 8% | 10% | 23% | 0% |  |
| LTCUSDT | 7% | 11% | 23% | 0% |  |
| AAVEUSDT | 7% | 7% | 20% | 0% |  |
| OPUSDT | 7% | 8% | 0% | 23% |  |
| INJUSDT | 6% | 11% | 21% | 0% |  |
| SEIUSDT | 6% | 7% | 20% | 0% |  |
| UNIUSDT | 6% | 7% | 19% | 0% |  |
| WIFUSDT | 6% | 7% | 20% | 0% |  |
| ADAUSDT | 6% | 6% | 0% | 20% |  |
| SOLUSDT | 6% | 7% | 0% | 18% |  |
| BCHUSDT | 6% | 7% | 17% | 0% |  |
| NEARUSDT | 6% | 7% | 0% | 24% |  |
| HBARUSDT | 6% | 6% | 20% | 0% |  |
| APTUSDT | 5% | 6% | 18% | 0% |  |
| DOTUSDT | 5% | 6% | 0% | 19% |  |
| ETCUSDT | 5% | 6% | 16% | 0% |  |
| AVAXUSDT | 5% | 5% | 17% | 0% |  |
| LINKUSDT | 5% | 5% | 17% | 0% |  |
| ATOMUSDT | 5% | 6% | 17% | 0% |  |
| SUIUSDT | 5% | 5% | 0% | 14% |  |
| DOGEUSDT | 5% | 5% | 18% | 0% |  |
| ARBUSDT | 5% | 7% | 20% | 0% |  |
| ETHUSDT | 4% | 4% | 0% | 13% |  |
| XRPUSDT | 4% | 4% | 15% | 0% |  |
| XLMUSDT | 4% | 5% | 17% | 0% |  |
| BTCUSDT | 4% | 4% | 14% | 0% |  |
| 1000PEPEUSDT | 4% | 4% | 15% | 0% |  |
