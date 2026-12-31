# Fast scouts (15-minute candles, 4-hour horizon) — forward record

Updated 2026-12-31 07:01 UTC. Predictions so far: 9581; scored (horizon passed): 9401. Current models trained to 2026-11-03; historical rows may use earlier models. Every prediction is written before its outcome is known. Information only: no bot trades these.


Prospective paper markouts: prospective_fastup_summary.json (separate hashed model cohorts; no real fills).
| Scout | forward AUC | flagged calls | hit rate when flagged | base rate | paper P&L of flags after costs |
|---|---|---|---|---|---|
| UpScout | 0.573 | 210 | 20.0% | 12.8% | -38 bp/trade |
| DownScout | 0.667 | 121 | 41.3% | 16.0% | -18 bp/trade |

Skill is real only if forward AUC stays above 0.55 and flagged hit rates stay above the base rate over hundreds of scored calls (history: UpScout AUC 0.61, DownScout 0.57 in 2025–26).

## What it said, and what came

| Scout | it said | it came | scored |
|---|---|---|---|
| UpScout | up to 10% | 9.0% | 3626 |
| UpScout | 10% to 20% | 14.8% | 5234 |
| UpScout | 20% to 30% | 19.5% | 472 |
| DownScout | up to 10% | 9.7% | 3556 |
| DownScout | 10% to 20% | 17.1% | 5073 |
| DownScout | 20% to 30% | 38.7% | 742 |

## Latest call (2026-12-31T06:45 UTC)

| coin | says up move 4h | says down move 4h | says trend turns up | says trend turns down | flags |
|---|---|---|---|---|---|
| ATOMUSDT | 18% | 15% | 0% | 32% |  |
| TRXUSDT | 16% | 11% | 29% | 0% |  |
| SEIUSDT | 16% | 14% | 0% | 32% |  |
| BNBUSDT | 14% | 8% | 0% | 24% |  |
| BTCUSDT | 14% | 7% | 0% | 27% |  |
| LTCUSDT | 14% | 9% | 0% | 27% |  |
| 1000PEPEUSDT | 12% | 9% | 28% | 0% |  |
| DOGEUSDT | 12% | 9% | 0% | 25% |  |
| ADAUSDT | 12% | 8% | 24% | 21% |  |
| ETHUSDT | 11% | 7% | 0% | 24% |  |
| BCHUSDT | 11% | 7% | 0% | 25% |  |
| ARBUSDT | 11% | 8% | 0% | 24% |  |
| INJUSDT | 11% | 9% | 0% | 26% |  |
| SUIUSDT | 11% | 7% | 24% | 0% |  |
| XLMUSDT | 11% | 10% | 27% | 0% |  |
| XRPUSDT | 10% | 8% | 26% | 0% |  |
| FILUSDT | 10% | 8% | 0% | 25% |  |
| LINKUSDT | 10% | 6% | 25% | 0% |  |
| ETCUSDT | 10% | 7% | 24% | 0% |  |
| HBARUSDT | 10% | 7% | 25% | 0% |  |
| AVAXUSDT | 10% | 7% | 0% | 23% |  |
| NEARUSDT | 9% | 7% | 21% | 0% |  |
| SOLUSDT | 9% | 7% | 23% | 0% |  |
| UNIUSDT | 9% | 6% | 22% | 0% |  |
| OPUSDT | 9% | 8% | 24% | 0% |  |
| APTUSDT | 9% | 7% | 24% | 0% |  |
| AAVEUSDT | 9% | 5% | 0% | 24% |  |
| DOTUSDT | 9% | 6% | 19% | 0% |  |
| TIAUSDT | 8% | 7% | 0% | 24% |  |
| WIFUSDT | 7% | 5% | 18% | 0% |  |
