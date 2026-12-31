# Fast scouts (15-minute candles, 4-hour horizon) — forward record

Updated 2026-12-31 18:01 UTC. Predictions so far: 9941; scored (horizon passed): 9761. Current models trained to 2026-11-03; historical rows may use earlier models. Every prediction is written before its outcome is known. Information only: no bot trades these.


Prospective paper markouts: prospective_fastup_summary.json (separate hashed model cohorts; no real fills).
| Scout | forward AUC | flagged calls | hit rate when flagged | base rate | paper P&L of flags after costs |
|---|---|---|---|---|---|
| UpScout | 0.573 | 210 | 20.0% | 12.4% | -38 bp/trade |
| DownScout | 0.672 | 122 | 41.0% | 16.7% | -18 bp/trade |

Skill is real only if forward AUC stays above 0.55 and flagged hit rates stay above the base rate over hundreds of scored calls (history: UpScout AUC 0.61, DownScout 0.57 in 2025–26).

## What it said, and what came

| Scout | it said | it came | scored |
|---|---|---|---|
| UpScout | up to 10% | 8.9% | 3716 |
| UpScout | 10% to 20% | 14.2% | 5500 |
| UpScout | 20% to 30% | 19.3% | 476 |
| DownScout | up to 10% | 10.0% | 3756 |
| DownScout | 10% to 20% | 18.2% | 5213 |
| DownScout | 20% to 30% | 39.9% | 762 |

## Latest call (2026-12-31T17:45 UTC)

| coin | says up move 4h | says down move 4h | says trend turns up | says trend turns down | flags |
|---|---|---|---|---|---|
| TRXUSDT | 15% | 10% | 32% | 0% |  |
| XLMUSDT | 13% | 13% | 27% | 0% |  |
| BNBUSDT | 13% | 10% | 32% | 0% |  |
| ETCUSDT | 12% | 11% | 34% | 0% |  |
| BTCUSDT | 12% | 11% | 33% | 0% |  |
| ADAUSDT | 12% | 10% | 33% | 0% |  |
| UNIUSDT | 12% | 10% | 33% | 0% |  |
| LTCUSDT | 12% | 10% | 31% | 0% |  |
| AVAXUSDT | 12% | 12% | 29% | 0% |  |
| ETHUSDT | 11% | 11% | 32% | 0% |  |
| SOLUSDT | 11% | 10% | 32% | 0% |  |
| DOTUSDT | 11% | 11% | 29% | 0% |  |
| DOGEUSDT | 11% | 10% | 31% | 0% |  |
| LINKUSDT | 11% | 10% | 33% | 0% |  |
| HBARUSDT | 11% | 11% | 27% | 0% |  |
| TIAUSDT | 10% | 9% | 28% | 0% |  |
| INJUSDT | 10% | 10% | 28% | 0% |  |
| APTUSDT | 10% | 10% | 30% | 0% |  |
| SUIUSDT | 10% | 10% | 27% | 0% |  |
| AAVEUSDT | 10% | 10% | 32% | 0% |  |
| XRPUSDT | 9% | 10% | 30% | 0% |  |
| FILUSDT | 9% | 10% | 25% | 0% |  |
| SEIUSDT | 9% | 9% | 26% | 0% |  |
| ATOMUSDT | 9% | 9% | 28% | 0% |  |
| ARBUSDT | 8% | 9% | 24% | 0% |  |
| NEARUSDT | 8% | 8% | 21% | 0% |  |
| BCHUSDT | 8% | 9% | 28% | 0% |  |
| 1000PEPEUSDT | 8% | 9% | 29% | 0% |  |
| OPUSDT | 8% | 9% | 28% | 0% |  |
| WIFUSDT | 7% | 9% | 26% | 0% |  |
