# Fast scouts (15-minute candles, 4-hour horizon) — forward record

Updated 2026-12-30 05:01 UTC. Predictions so far: 8711; scored (horizon passed): 8531. Current models trained to 2026-11-03; historical rows may use earlier models. Every prediction is written before its outcome is known. Information only: no bot trades these.


Prospective paper markouts: prospective_fastup_summary.json (separate hashed model cohorts; no real fills).
| Scout | forward AUC | flagged calls | hit rate when flagged | base rate | paper P&L of flags after costs |
|---|---|---|---|---|---|
| UpScout | 0.570 | 209 | 19.6% | 10.3% | -39 bp/trade |
| DownScout | 0.662 | 117 | 42.7% | 16.5% | -15 bp/trade |

Skill is real only if forward AUC stays above 0.55 and flagged hit rates stay above the base rate over hundreds of scored calls (history: UpScout AUC 0.61, DownScout 0.57 in 2025–26).

## What it said, and what came

| Scout | it said | it came | scored |
|---|---|---|---|
| UpScout | up to 10% | 7.9% | 3516 |
| UpScout | 10% to 20% | 11.3% | 4507 |
| UpScout | 20% to 30% | 19.1% | 439 |
| DownScout | up to 10% | 10.2% | 3340 |
| DownScout | 10% to 20% | 17.6% | 4467 |
| DownScout | 20% to 30% | 39.9% | 694 |

## Latest call (2026-12-30T04:45 UTC)

| coin | says up move 4h | says down move 4h | says trend turns up | says trend turns down | flags |
|---|---|---|---|---|---|
| WIFUSDT | 15% | 14% | 0% | 31% |  |
| BTCUSDT | 12% | 12% | 30% | 0% |  |
| BNBUSDT | 12% | 13% | 29% | 0% |  |
| 1000PEPEUSDT | 12% | 10% | 25% | 0% |  |
| XRPUSDT | 12% | 13% | 30% | 0% |  |
| DOTUSDT | 11% | 10% | 23% | 0% |  |
| BCHUSDT | 11% | 12% | 0% | 27% |  |
| DOGEUSDT | 11% | 12% | 29% | 0% |  |
| NEARUSDT | 11% | 10% | 24% | 0% |  |
| ETHUSDT | 10% | 12% | 0% | 27% |  |
| SOLUSDT | 10% | 12% | 27% | 0% |  |
| AVAXUSDT | 10% | 12% | 26% | 0% |  |
| ETCUSDT | 10% | 11% | 26% | 0% |  |
| XLMUSDT | 10% | 11% | 26% | 0% |  |
| HBARUSDT | 10% | 12% | 26% | 0% |  |
| ADAUSDT | 10% | 11% | 26% | 0% |  |
| INJUSDT | 10% | 10% | 0% | 25% |  |
| TIAUSDT | 10% | 9% | 23% | 0% |  |
| TRXUSDT | 10% | 10% | 0% | 22% |  |
| LINKUSDT | 10% | 11% | 25% | 0% |  |
| APTUSDT | 10% | 11% | 23% | 0% |  |
| SUIUSDT | 10% | 11% | 24% | 0% |  |
| SEIUSDT | 9% | 11% | 24% | 0% |  |
| ATOMUSDT | 9% | 11% | 23% | 0% |  |
| ARBUSDT | 9% | 11% | 26% | 0% |  |
| OPUSDT | 9% | 11% | 24% | 0% |  |
| FILUSDT | 9% | 10% | 20% | 0% |  |
| LTCUSDT | 9% | 11% | 23% | 0% |  |
| AAVEUSDT | 8% | 9% | 23% | 0% |  |
| UNIUSDT | 8% | 10% | 22% | 0% |  |
