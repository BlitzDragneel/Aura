# Fast scouts (15-minute candles, 4-hour horizon) — forward record

Updated 2026-12-31 06:36 UTC. Predictions so far: 9551; scored (horizon passed): 9371. Current models trained to 2026-11-03; historical rows may use earlier models. Every prediction is written before its outcome is known. Information only: no bot trades these.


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

## Latest call (2026-12-31T06:15 UTC)

| coin | says up move 4h | says down move 4h | says trend turns up | says trend turns down | flags |
|---|---|---|---|---|---|
| ATOMUSDT | 19% | 14% | 0% | 30% |  |
| TRXUSDT | 17% | 10% | 30% | 0% |  |
| SEIUSDT | 15% | 12% | 29% | 0% |  |
| BNBUSDT | 15% | 7% | 0% | 23% |  |
| BTCUSDT | 14% | 6% | 0% | 21% |  |
| LTCUSDT | 13% | 7% | 0% | 22% |  |
| 1000PEPEUSDT | 13% | 10% | 29% | 0% |  |
| INJUSDT | 12% | 7% | 0% | 23% |  |
| BCHUSDT | 12% | 6% | 0% | 24% |  |
| DOGEUSDT | 12% | 7% | 0% | 21% |  |
| XLMUSDT | 11% | 8% | 27% | 0% |  |
| ADAUSDT | 11% | 6% | 24% | 0% |  |
| HBARUSDT | 11% | 8% | 26% | 0% |  |
| ARBUSDT | 10% | 7% | 0% | 20% |  |
| ETHUSDT | 10% | 5% | 0% | 20% |  |
| AVAXUSDT | 10% | 6% | 24% | 0% |  |
| SUIUSDT | 10% | 6% | 24% | 0% |  |
| NEARUSDT | 10% | 7% | 22% | 0% |  |
| XRPUSDT | 10% | 6% | 24% | 0% |  |
| FILUSDT | 9% | 6% | 0% | 21% |  |
| DOTUSDT | 9% | 6% | 23% | 0% |  |
| APTUSDT | 9% | 6% | 25% | 0% |  |
| ETCUSDT | 9% | 5% | 24% | 0% |  |
| SOLUSDT | 9% | 6% | 19% | 0% |  |
| LINKUSDT | 9% | 5% | 23% | 0% |  |
| UNIUSDT | 9% | 5% | 21% | 0% |  |
| OPUSDT | 9% | 7% | 21% | 0% |  |
| AAVEUSDT | 9% | 4% | 0% | 20% |  |
| TIAUSDT | 8% | 6% | 0% | 22% |  |
| WIFUSDT | 7% | 5% | 18% | 0% |  |
