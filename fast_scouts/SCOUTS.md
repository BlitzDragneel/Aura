# Fast scouts (15-minute candles, 4-hour horizon) — forward record

Updated 2026-12-27 16:31 UTC. Predictions so far: 6611; scored (horizon passed): 6461. Current models trained to 2026-11-03; historical rows may use earlier models. Every prediction is written before its outcome is known. Information only: no bot trades these.


Prospective paper markouts: prospective_fastup_summary.json (separate hashed model cohorts; no real fills).
| Scout | forward AUC | flagged calls | hit rate when flagged | base rate | paper P&L of flags after costs |
|---|---|---|---|---|---|
| UpScout | 0.612 | 82 | 46.3% | 11.0% | +73 bp/trade |
| DownScout | 0.668 | 87 | 33.3% | 15.1% | -55 bp/trade |

Skill is real only if forward AUC stays above 0.55 and flagged hit rates stay above the base rate over hundreds of scored calls (history: UpScout AUC 0.61, DownScout 0.57 in 2025–26).

## What it said, and what came

| Scout | it said | it came | scored |
|---|---|---|---|
| UpScout | up to 10% | 8.0% | 3306 |
| UpScout | 10% to 20% | 12.8% | 2894 |
| UpScout | 20% to 30% | 28.7% | 247 |
| DownScout | up to 10% | 9.7% | 3207 |
| DownScout | 10% to 20% | 18.1% | 2777 |
| DownScout | 20% to 30% | 35.9% | 448 |

## Latest call (2026-12-27T16:15 UTC)

| coin | says up move 4h | says down move 4h | says trend turns up | says trend turns down | flags |
|---|---|---|---|---|---|
| TRXUSDT | 17% | 15% | 34% | 0% |  |
| BCHUSDT | 16% | 18% | 0% | 30% |  |
| ATOMUSDT | 16% | 15% | 30% | 0% |  |
| DOGEUSDT | 16% | 18% | 31% | 0% |  |
| ARBUSDT | 16% | 18% | 30% | 0% |  |
| OPUSDT | 16% | 18% | 32% | 0% |  |
| XRPUSDT | 16% | 18% | 30% | 0% |  |
| BNBUSDT | 15% | 17% | 0% | 27% |  |
| ETHUSDT | 15% | 17% | 0% | 27% |  |
| BTCUSDT | 15% | 16% | 0% | 28% |  |
| SOLUSDT | 15% | 18% | 0% | 30% |  |
| ETCUSDT | 15% | 16% | 31% | 0% |  |
| SEIUSDT | 15% | 15% | 31% | 0% |  |
| UNIUSDT | 15% | 18% | 30% | 0% |  |
| 1000PEPEUSDT | 15% | 16% | 30% | 0% |  |
| AAVEUSDT | 15% | 16% | 30% | 0% |  |
| AVAXUSDT | 15% | 16% | 31% | 0% |  |
| XLMUSDT | 15% | 15% | 30% | 0% |  |
| LINKUSDT | 15% | 16% | 31% | 0% |  |
| ADAUSDT | 15% | 18% | 30% | 0% |  |
| HBARUSDT | 14% | 17% | 0% | 30% |  |
| TIAUSDT | 14% | 17% | 29% | 0% |  |
| INJUSDT | 14% | 17% | 28% | 0% |  |
| LTCUSDT | 14% | 16% | 29% | 0% |  |
| SUIUSDT | 14% | 14% | 32% | 0% |  |
| APTUSDT | 14% | 15% | 29% | 0% |  |
| DOTUSDT | 14% | 15% | 30% | 0% |  |
| FILUSDT | 13% | 16% | 29% | 0% |  |
| WIFUSDT | 13% | 16% | 0% | 29% |  |
| NEARUSDT | 13% | 16% | 28% | 0% |  |
