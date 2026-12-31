# Fast scouts (15-minute candles, 4-hour horizon) — forward record

Updated 2026-12-31 06:01 UTC. Predictions so far: 9521; scored (horizon passed): 9371. Current models trained to 2026-11-03; historical rows may use earlier models. Every prediction is written before its outcome is known. Information only: no bot trades these.


Prospective paper markouts: prospective_fastup_summary.json (separate hashed model cohorts; no real fills).
| Scout | forward AUC | flagged calls | hit rate when flagged | base rate | paper P&L of flags after costs |
|---|---|---|---|---|---|
| UpScout | 0.573 | 210 | 20.0% | 12.8% | -38 bp/trade |
| DownScout | 0.667 | 121 | 41.3% | 16.0% | -18 bp/trade |

Skill is real only if forward AUC stays above 0.55 and flagged hit rates stay above the base rate over hundreds of scored calls (history: UpScout AUC 0.61, DownScout 0.57 in 2025–26).

## What it said, and what came

| Scout | it said | it came | scored |
|---|---|---|---|
| UpScout | up to 10% | 9.1% | 3612 |
| UpScout | 10% to 20% | 14.8% | 5218 |
| UpScout | 20% to 30% | 19.5% | 472 |
| DownScout | up to 10% | 9.7% | 3528 |
| DownScout | 10% to 20% | 17.1% | 5071 |
| DownScout | 20% to 30% | 38.7% | 742 |

## Latest call (2026-12-31T05:45 UTC)

| coin | says up move 4h | says down move 4h | says trend turns up | says trend turns down | flags |
|---|---|---|---|---|---|
| ATOMUSDT | 17% | 9% | 0% | 24% |  |
| BNBUSDT | 16% | 7% | 0% | 21% |  |
| TRXUSDT | 15% | 9% | 32% | 0% |  |
| BTCUSDT | 15% | 6% | 0% | 19% |  |
| LTCUSDT | 15% | 8% | 0% | 22% |  |
| BCHUSDT | 14% | 6% | 0% | 18% |  |
| 1000PEPEUSDT | 13% | 8% | 29% | 0% |  |
| AVAXUSDT | 13% | 6% | 34% | 0% |  |
| DOGEUSDT | 12% | 6% | 0% | 19% |  |
| ETHUSDT | 12% | 6% | 0% | 20% |  |
| ADAUSDT | 12% | 6% | 27% | 0% |  |
| XLMUSDT | 12% | 7% | 30% | 0% |  |
| XRPUSDT | 12% | 6% | 27% | 0% |  |
| SUIUSDT | 12% | 6% | 0% | 17% |  |
| NEARUSDT | 11% | 6% | 23% | 0% |  |
| INJUSDT | 11% | 7% | 0% | 20% |  |
| ARBUSDT | 11% | 6% | 0% | 18% |  |
| ETCUSDT | 11% | 6% | 0% | 13% |  |
| LINKUSDT | 11% | 6% | 28% | 0% |  |
| SOLUSDT | 11% | 7% | 0% | 17% |  |
| UNIUSDT | 10% | 5% | 24% | 0% |  |
| HBARUSDT | 10% | 6% | 26% | 0% |  |
| FILUSDT | 10% | 6% | 0% | 17% |  |
| AAVEUSDT | 10% | 4% | 25% | 0% |  |
| APTUSDT | 10% | 6% | 0% | 19% |  |
| OPUSDT | 10% | 7% | 26% | 0% |  |
| DOTUSDT | 9% | 5% | 0% | 17% |  |
| SEIUSDT | 9% | 6% | 24% | 0% |  |
| TIAUSDT | 9% | 5% | 0% | 16% |  |
| WIFUSDT | 8% | 5% | 0% | 15% |  |
