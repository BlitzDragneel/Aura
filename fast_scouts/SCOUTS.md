# Fast scouts (15-minute candles, 4-hour horizon) — forward record

Updated 2026-12-30 10:01 UTC. Predictions so far: 8861; scored (horizon passed): 8711. Current models trained to 2026-11-03; historical rows may use earlier models. Every prediction is written before its outcome is known. Information only: no bot trades these.


Prospective paper markouts: prospective_fastup_summary.json (separate hashed model cohorts; no real fills).
| Scout | forward AUC | flagged calls | hit rate when flagged | base rate | paper P&L of flags after costs |
|---|---|---|---|---|---|
| UpScout | 0.562 | 209 | 19.6% | 11.1% | -39 bp/trade |
| DownScout | 0.663 | 117 | 42.7% | 16.1% | -15 bp/trade |

Skill is real only if forward AUC stays above 0.55 and flagged hit rates stay above the base rate over hundreds of scored calls (history: UpScout AUC 0.61, DownScout 0.57 in 2025–26).

## What it said, and what came

| Scout | it said | it came | scored |
|---|---|---|---|
| UpScout | up to 10% | 8.7% | 3577 |
| UpScout | 10% to 20% | 12.2% | 4626 |
| UpScout | 20% to 30% | 19.1% | 439 |
| DownScout | up to 10% | 10.1% | 3369 |
| DownScout | 10% to 20% | 17.0% | 4618 |
| DownScout | 20% to 30% | 39.9% | 694 |

## Latest call (2026-12-30T09:45 UTC)

| coin | says up move 4h | says down move 4h | says trend turns up | says trend turns down | flags |
|---|---|---|---|---|---|
| SOLUSDT | 13% | 12% | 0% | 29% |  |
| SEIUSDT | 13% | 11% | 0% | 29% |  |
| TIAUSDT | 12% | 11% | 0% | 28% |  |
| DOTUSDT | 12% | 11% | 0% | 29% |  |
| AVAXUSDT | 12% | 10% | 0% | 27% |  |
| 1000PEPEUSDT | 12% | 10% | 0% | 26% |  |
| ETHUSDT | 12% | 10% | 0% | 26% |  |
| INJUSDT | 12% | 9% | 0% | 26% |  |
| XLMUSDT | 12% | 11% | 23% | 0% |  |
| HBARUSDT | 12% | 12% | 23% | 0% |  |
| ETCUSDT | 12% | 11% | 0% | 27% |  |
| APTUSDT | 12% | 9% | 0% | 25% |  |
| BCHUSDT | 11% | 9% | 0% | 25% |  |
| WIFUSDT | 11% | 10% | 0% | 27% |  |
| XRPUSDT | 11% | 11% | 0% | 24% |  |
| BNBUSDT | 11% | 11% | 0% | 25% |  |
| BTCUSDT | 11% | 10% | 0% | 26% |  |
| NEARUSDT | 11% | 11% | 0% | 29% |  |
| LINKUSDT | 11% | 11% | 0% | 25% |  |
| OPUSDT | 11% | 10% | 0% | 25% |  |
| FILUSDT | 11% | 9% | 0% | 25% |  |
| TRXUSDT | 11% | 8% | 25% | 0% |  |
| DOGEUSDT | 10% | 9% | 0% | 24% |  |
| UNIUSDT | 10% | 11% | 22% | 0% |  |
| ATOMUSDT | 10% | 9% | 0% | 25% |  |
| ADAUSDT | 10% | 9% | 0% | 23% |  |
| ARBUSDT | 10% | 11% | 0% | 26% |  |
| SUIUSDT | 10% | 9% | 0% | 25% |  |
| AAVEUSDT | 9% | 11% | 0% | 28% |  |
| LTCUSDT | 9% | 12% | 0% | 24% |  |
