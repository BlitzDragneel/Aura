# Fast scouts (15-minute candles, 4-hour horizon) — forward record

Updated 2026-12-29 04:01 UTC. Predictions so far: 7841; scored (horizon passed): 7661. Current models trained to 2026-11-03; historical rows may use earlier models. Every prediction is written before its outcome is known. Information only: no bot trades these.


Prospective paper markouts: prospective_fastup_summary.json (separate hashed model cohorts; no real fills).
| Scout | forward AUC | flagged calls | hit rate when flagged | base rate | paper P&L of flags after costs |
|---|---|---|---|---|---|
| UpScout | 0.570 | 206 | 19.9% | 10.7% | -39 bp/trade |
| DownScout | 0.680 | 117 | 42.7% | 17.2% | -15 bp/trade |

Skill is real only if forward AUC stays above 0.55 and flagged hit rates stay above the base rate over hundreds of scored calls (history: UpScout AUC 0.61, DownScout 0.57 in 2025–26).

## What it said, and what came

| Scout | it said | it came | scored |
|---|---|---|---|
| UpScout | up to 10% | 8.3% | 3332 |
| UpScout | 10% to 20% | 11.9% | 3833 |
| UpScout | 20% to 30% | 19.0% | 427 |
| DownScout | up to 10% | 9.7% | 3208 |
| DownScout | 10% to 20% | 19.3% | 3755 |
| DownScout | 20% to 30% | 41.0% | 668 |

## Latest call (2026-12-29T03:45 UTC)

| coin | says up move 4h | says down move 4h | says trend turns up | says trend turns down | flags |
|---|---|---|---|---|---|
| UNIUSDT | 17% | 19% | 0% | 34% |  |
| INJUSDT | 15% | 15% | 0% | 30% |  |
| LINKUSDT | 15% | 15% | 0% | 30% |  |
| AAVEUSDT | 14% | 15% | 0% | 32% |  |
| ARBUSDT | 14% | 12% | 0% | 29% |  |
| OPUSDT | 13% | 12% | 0% | 28% |  |
| HBARUSDT | 13% | 12% | 0% | 27% |  |
| FILUSDT | 12% | 13% | 0% | 29% |  |
| NEARUSDT | 12% | 11% | 0% | 31% |  |
| ETCUSDT | 12% | 11% | 0% | 26% |  |
| APTUSDT | 12% | 11% | 0% | 27% |  |
| DOTUSDT | 12% | 11% | 0% | 26% |  |
| TRXUSDT | 12% | 10% | 0% | 21% |  |
| ATOMUSDT | 12% | 10% | 0% | 25% |  |
| TIAUSDT | 12% | 9% | 0% | 25% |  |
| XLMUSDT | 11% | 10% | 0% | 23% |  |
| SEIUSDT | 11% | 10% | 0% | 25% |  |
| SUIUSDT | 11% | 10% | 0% | 26% |  |
| BCHUSDT | 11% | 9% | 0% | 24% |  |
| WIFUSDT | 11% | 10% | 0% | 25% |  |
| ETHUSDT | 11% | 9% | 0% | 26% |  |
| ADAUSDT | 10% | 9% | 0% | 24% |  |
| BNBUSDT | 10% | 9% | 0% | 23% |  |
| AVAXUSDT | 10% | 9% | 0% | 23% |  |
| 1000PEPEUSDT | 10% | 10% | 0% | 23% |  |
| SOLUSDT | 10% | 8% | 0% | 23% |  |
| BTCUSDT | 9% | 9% | 0% | 25% |  |
| DOGEUSDT | 9% | 8% | 0% | 22% |  |
| LTCUSDT | 9% | 10% | 0% | 23% |  |
| XRPUSDT | 9% | 9% | 21% | 0% |  |
