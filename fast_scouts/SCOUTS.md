# Fast scouts (15-minute candles, 4-hour horizon) — forward record

Updated 2027-01-01 02:03 UTC. Predictions so far: 10241; scored (horizon passed): 10061. Current models trained to 2026-11-03; historical rows may use earlier models. Every prediction is written before its outcome is known. Information only: no bot trades these.


Prospective paper markouts: prospective_fastup_summary.json (separate hashed model cohorts; no real fills).
| Scout | forward AUC | flagged calls | hit rate when flagged | base rate | paper P&L of flags after costs |
|---|---|---|---|---|---|
| UpScout | 0.576 | 210 | 20.0% | 12.1% | -38 bp/trade |
| DownScout | 0.678 | 122 | 41.0% | 16.8% | -18 bp/trade |

Skill is real only if forward AUC stays above 0.55 and flagged hit rates stay above the base rate over hundreds of scored calls (history: UpScout AUC 0.61, DownScout 0.57 in 2025–26).

## What it said, and what came

| Scout | it said | it came | scored |
|---|---|---|---|
| UpScout | up to 10% | 8.6% | 3873 |
| UpScout | 10% to 20% | 13.9% | 5643 |
| UpScout | 20% to 30% | 19.3% | 476 |
| DownScout | up to 10% | 9.6% | 3914 |
| DownScout | 10% to 20% | 18.9% | 5352 |
| DownScout | 20% to 30% | 39.7% | 765 |

## Latest call (2027-01-01T01:45 UTC)

| coin | says up move 4h | says down move 4h | says trend turns up | says trend turns down | flags |
|---|---|---|---|---|---|
| TRXUSDT | 14% | 9% | 27% | 0% |  |
| FILUSDT | 10% | 9% | 27% | 0% |  |
| SOLUSDT | 8% | 8% | 21% | 0% |  |
| LINKUSDT | 8% | 9% | 24% | 0% |  |
| AAVEUSDT | 8% | 8% | 24% | 0% |  |
| SUIUSDT | 8% | 8% | 24% | 0% |  |
| SEIUSDT | 7% | 8% | 0% | 24% |  |
| BNBUSDT | 7% | 8% | 19% | 0% |  |
| ETHUSDT | 7% | 9% | 22% | 0% |  |
| WIFUSDT | 7% | 7% | 21% | 0% |  |
| XLMUSDT | 7% | 8% | 22% | 0% |  |
| AVAXUSDT | 7% | 8% | 22% | 0% |  |
| HBARUSDT | 7% | 8% | 25% | 0% |  |
| INJUSDT | 7% | 9% | 23% | 0% |  |
| TIAUSDT | 7% | 7% | 0% | 23% |  |
| APTUSDT | 7% | 7% | 23% | 0% |  |
| BTCUSDT | 7% | 8% | 21% | 0% |  |
| XRPUSDT | 7% | 8% | 22% | 0% |  |
| ADAUSDT | 7% | 8% | 21% | 0% |  |
| UNIUSDT | 7% | 7% | 22% | 0% |  |
| DOGEUSDT | 7% | 7% | 20% | 0% |  |
| 1000PEPEUSDT | 7% | 6% | 21% | 0% |  |
| ETCUSDT | 6% | 8% | 21% | 0% |  |
| LTCUSDT | 6% | 7% | 21% | 0% |  |
| BCHUSDT | 6% | 7% | 21% | 0% |  |
| ATOMUSDT | 6% | 6% | 21% | 0% |  |
| ARBUSDT | 6% | 6% | 21% | 0% |  |
| OPUSDT | 6% | 5% | 19% | 0% |  |
| NEARUSDT | 5% | 5% | 21% | 0% |  |
| DOTUSDT | 5% | 5% | 18% | 0% |  |
