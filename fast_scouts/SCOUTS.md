# Fast scouts (15-minute candles, 4-hour horizon) — forward record

Updated 2026-12-27 17:01 UTC. Predictions so far: 6641; scored (horizon passed): 6491. Current models trained to 2026-11-03; historical rows may use earlier models. Every prediction is written before its outcome is known. Information only: no bot trades these.


Prospective paper markouts: prospective_fastup_summary.json (separate hashed model cohorts; no real fills).
| Scout | forward AUC | flagged calls | hit rate when flagged | base rate | paper P&L of flags after costs |
|---|---|---|---|---|---|
| UpScout | 0.611 | 82 | 46.3% | 11.0% | +73 bp/trade |
| DownScout | 0.668 | 87 | 33.3% | 15.2% | -55 bp/trade |

Skill is real only if forward AUC stays above 0.55 and flagged hit rates stay above the base rate over hundreds of scored calls (history: UpScout AUC 0.61, DownScout 0.57 in 2025–26).

## What it said, and what came

| Scout | it said | it came | scored |
|---|---|---|---|
| UpScout | up to 10% | 8.0% | 3306 |
| UpScout | 10% to 20% | 12.7% | 2923 |
| UpScout | 20% to 30% | 28.6% | 248 |
| DownScout | up to 10% | 9.7% | 3207 |
| DownScout | 10% to 20% | 18.1% | 2807 |
| DownScout | 20% to 30% | 35.9% | 448 |

## Latest call (2026-12-27T16:45 UTC)

| coin | says up move 4h | says down move 4h | says trend turns up | says trend turns down | flags |
|---|---|---|---|---|---|
| TRXUSDT | 16% | 14% | 34% | 0% |  |
| BNBUSDT | 15% | 15% | 0% | 28% |  |
| BCHUSDT | 15% | 15% | 0% | 29% |  |
| ATOMUSDT | 15% | 15% | 30% | 0% |  |
| SEIUSDT | 15% | 17% | 29% | 0% |  |
| OPUSDT | 14% | 17% | 29% | 0% |  |
| ETCUSDT | 14% | 16% | 27% | 0% |  |
| ETHUSDT | 14% | 15% | 0% | 27% |  |
| XLMUSDT | 14% | 15% | 28% | 0% |  |
| BTCUSDT | 14% | 14% | 0% | 27% |  |
| XRPUSDT | 14% | 14% | 26% | 0% |  |
| SOLUSDT | 14% | 15% | 0% | 28% |  |
| DOGEUSDT | 14% | 16% | 26% | 0% |  |
| WIFUSDT | 13% | 18% | 0% | 30% |  |
| AVAXUSDT | 13% | 15% | 27% | 0% |  |
| LINKUSDT | 13% | 14% | 0% | 27% |  |
| AAVEUSDT | 13% | 14% | 26% | 0% |  |
| LTCUSDT | 13% | 15% | 29% | 0% |  |
| HBARUSDT | 13% | 15% | 0% | 28% |  |
| SUIUSDT | 13% | 14% | 26% | 0% |  |
| ADAUSDT | 13% | 15% | 28% | 0% |  |
| ARBUSDT | 12% | 16% | 27% | 0% |  |
| 1000PEPEUSDT | 12% | 14% | 0% | 29% |  |
| FILUSDT | 12% | 15% | 24% | 0% |  |
| INJUSDT | 12% | 14% | 26% | 0% |  |
| APTUSDT | 12% | 14% | 25% | 0% |  |
| DOTUSDT | 12% | 14% | 25% | 0% |  |
| TIAUSDT | 11% | 13% | 0% | 28% |  |
| NEARUSDT | 11% | 14% | 25% | 0% |  |
| UNIUSDT | 10% | 12% | 28% | 0% |  |
