# Fast scouts (15-minute candles, 4-hour horizon) — forward record

Updated 2026-12-27 16:01 UTC. Predictions so far: 6581; scored (horizon passed): 6461. Current models trained to 2026-11-03; historical rows may use earlier models. Every prediction is written before its outcome is known. Information only: no bot trades these.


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

## Latest call (2026-12-27T15:45 UTC)

| coin | says up move 4h | says down move 4h | says trend turns up | says trend turns down | flags |
|---|---|---|---|---|---|
| TRXUSDT | 18% | 18% | 32% | 0% |  |
| BCHUSDT | 15% | 16% | 0% | 29% |  |
| HBARUSDT | 15% | 17% | 0% | 31% |  |
| UNIUSDT | 15% | 20% | 32% | 0% |  |
| ETHUSDT | 15% | 16% | 0% | 29% |  |
| BNBUSDT | 14% | 15% | 26% | 0% |  |
| SOLUSDT | 14% | 15% | 0% | 28% |  |
| ATOMUSDT | 14% | 17% | 29% | 0% |  |
| BTCUSDT | 14% | 15% | 0% | 28% |  |
| AAVEUSDT | 14% | 15% | 32% | 0% |  |
| XRPUSDT | 13% | 16% | 28% | 0% |  |
| WIFUSDT | 13% | 18% | 0% | 30% |  |
| LINKUSDT | 13% | 15% | 27% | 0% |  |
| SEIUSDT | 13% | 16% | 28% | 0% |  |
| ETCUSDT | 13% | 16% | 28% | 0% |  |
| DOGEUSDT | 13% | 17% | 29% | 0% |  |
| XLMUSDT | 13% | 16% | 27% | 0% |  |
| LTCUSDT | 13% | 16% | 0% | 29% |  |
| OPUSDT | 12% | 17% | 28% | 0% |  |
| AVAXUSDT | 12% | 15% | 0% | 27% |  |
| SUIUSDT | 12% | 15% | 28% | 0% |  |
| 1000PEPEUSDT | 12% | 16% | 26% | 0% |  |
| APTUSDT | 12% | 16% | 26% | 0% |  |
| ARBUSDT | 12% | 18% | 26% | 0% |  |
| FILUSDT | 12% | 15% | 26% | 0% |  |
| ADAUSDT | 11% | 16% | 26% | 0% |  |
| TIAUSDT | 11% | 14% | 26% | 0% |  |
| INJUSDT | 11% | 15% | 24% | 0% |  |
| DOTUSDT | 11% | 15% | 26% | 0% |  |
| NEARUSDT | 11% | 17% | 24% | 0% |  |
