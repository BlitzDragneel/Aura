# Fast scouts (15-minute candles, 4-hour horizon) — forward record

Updated 2027-01-01 07:01 UTC. Predictions so far: 10391; scored (horizon passed): 10271. Current models trained to 2026-11-03; historical rows may use earlier models. Every prediction is written before its outcome is known. Information only: no bot trades these.


Prospective paper markouts: prospective_fastup_summary.json (separate hashed model cohorts; no real fills).
| Scout | forward AUC | flagged calls | hit rate when flagged | base rate | paper P&L of flags after costs |
|---|---|---|---|---|---|
| UpScout | 0.580 | 210 | 20.0% | 11.9% | -38 bp/trade |
| DownScout | 0.682 | 122 | 41.0% | 16.5% | -18 bp/trade |

Skill is real only if forward AUC stays above 0.55 and flagged hit rates stay above the base rate over hundreds of scored calls (history: UpScout AUC 0.61, DownScout 0.57 in 2025–26).

## What it said, and what came

| Scout | it said | it came | scored |
|---|---|---|---|
| UpScout | up to 10% | 8.3% | 4050 |
| UpScout | 10% to 20% | 13.8% | 5676 |
| UpScout | 20% to 30% | 19.3% | 476 |
| DownScout | up to 10% | 9.3% | 4082 |
| DownScout | 10% to 20% | 18.7% | 5394 |
| DownScout | 20% to 30% | 39.7% | 765 |

## Latest call (2027-01-01T06:45 UTC)

| coin | says up move 4h | says down move 4h | says trend turns up | says trend turns down | flags |
|---|---|---|---|---|---|
| TIAUSDT | 13% | 16% | 0% | 35% |  |
| TRXUSDT | 10% | 8% | 23% | 0% |  |
| FILUSDT | 9% | 9% | 23% | 0% |  |
| OPUSDT | 9% | 10% | 0% | 29% |  |
| NEARUSDT | 8% | 14% | 0% | 32% |  |
| BNBUSDT | 8% | 8% | 20% | 0% |  |
| SEIUSDT | 7% | 8% | 19% | 0% |  |
| DOTUSDT | 7% | 9% | 0% | 27% |  |
| LTCUSDT | 7% | 9% | 22% | 0% |  |
| AAVEUSDT | 7% | 7% | 22% | 0% |  |
| ADAUSDT | 7% | 8% | 0% | 26% |  |
| APTUSDT | 7% | 7% | 0% | 25% |  |
| WIFUSDT | 7% | 8% | 18% | 0% |  |
| INJUSDT | 7% | 8% | 24% | 0% |  |
| HBARUSDT | 7% | 7% | 0% | 24% |  |
| ETCUSDT | 6% | 8% | 0% | 23% |  |
| AVAXUSDT | 6% | 7% | 0% | 21% |  |
| ETHUSDT | 6% | 7% | 0% | 23% |  |
| UNIUSDT | 6% | 7% | 17% | 0% |  |
| ATOMUSDT | 6% | 7% | 20% | 0% |  |
| DOGEUSDT | 6% | 7% | 0% | 23% |  |
| LINKUSDT | 6% | 6% | 0% | 22% |  |
| SOLUSDT | 6% | 6% | 17% | 0% |  |
| BCHUSDT | 5% | 6% | 21% | 0% |  |
| XLMUSDT | 5% | 5% | 20% | 0% |  |
| 1000PEPEUSDT | 5% | 4% | 0% | 21% |  |
| SUIUSDT | 5% | 4% | 0% | 19% |  |
| ARBUSDT | 5% | 5% | 20% | 0% |  |
| XRPUSDT | 4% | 4% | 14% | 0% |  |
| BTCUSDT | 4% | 4% | 16% | 0% |  |
