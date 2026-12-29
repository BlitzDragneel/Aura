# Fast scouts (15-minute candles, 4-hour horizon) — forward record

Updated 2026-12-29 11:01 UTC. Predictions so far: 8081; scored (horizon passed): 7901. Current models trained to 2026-11-03; historical rows may use earlier models. Every prediction is written before its outcome is known. Information only: no bot trades these.


Prospective paper markouts: prospective_fastup_summary.json (separate hashed model cohorts; no real fills).
| Scout | forward AUC | flagged calls | hit rate when flagged | base rate | paper P&L of flags after costs |
|---|---|---|---|---|---|
| UpScout | 0.574 | 207 | 19.8% | 10.9% | -38 bp/trade |
| DownScout | 0.672 | 117 | 42.7% | 17.1% | -15 bp/trade |

Skill is real only if forward AUC stays above 0.55 and flagged hit rates stay above the base rate over hundreds of scored calls (history: UpScout AUC 0.61, DownScout 0.57 in 2025–26).

## What it said, and what came

| Scout | it said | it came | scored |
|---|---|---|---|
| UpScout | up to 10% | 8.1% | 3398 |
| UpScout | 10% to 20% | 12.4% | 4005 |
| UpScout | 20% to 30% | 18.9% | 429 |
| DownScout | up to 10% | 10.3% | 3277 |
| DownScout | 10% to 20% | 18.7% | 3925 |
| DownScout | 20% to 30% | 41.0% | 669 |

## Latest call (2026-12-29T10:45 UTC)

| coin | says up move 4h | says down move 4h | says trend turns up | says trend turns down | flags |
|---|---|---|---|---|---|
| TRXUSDT | 21% | 19% | 0% | 34% |  |
| XRPUSDT | 18% | 16% | 34% | 0% |  |
| DOGEUSDT | 17% | 16% | 31% | 0% |  |
| ETCUSDT | 16% | 16% | 30% | 0% |  |
| XLMUSDT | 16% | 17% | 30% | 0% |  |
| DOTUSDT | 15% | 16% | 29% | 0% |  |
| SEIUSDT | 15% | 14% | 33% | 0% |  |
| FILUSDT | 15% | 16% | 0% | 31% |  |
| ATOMUSDT | 15% | 15% | 0% | 31% |  |
| OPUSDT | 15% | 15% | 31% | 0% |  |
| INJUSDT | 15% | 15% | 30% | 0% |  |
| LTCUSDT | 15% | 16% | 0% | 29% |  |
| WIFUSDT | 15% | 16% | 0% | 32% |  |
| ARBUSDT | 15% | 16% | 30% | 0% |  |
| BTCUSDT | 14% | 16% | 30% | 0% |  |
| AVAXUSDT | 14% | 17% | 28% | 0% |  |
| APTUSDT | 14% | 15% | 30% | 0% |  |
| HBARUSDT | 14% | 14% | 30% | 0% |  |
| ETHUSDT | 14% | 16% | 30% | 0% |  |
| SUIUSDT | 14% | 15% | 29% | 0% |  |
| TIAUSDT | 14% | 13% | 28% | 0% |  |
| LINKUSDT | 14% | 15% | 29% | 0% |  |
| 1000PEPEUSDT | 14% | 15% | 27% | 0% |  |
| ADAUSDT | 14% | 16% | 28% | 0% |  |
| SOLUSDT | 13% | 16% | 28% | 0% |  |
| BNBUSDT | 13% | 17% | 29% | 0% |  |
| AAVEUSDT | 13% | 15% | 27% | 0% |  |
| NEARUSDT | 13% | 13% | 0% | 28% |  |
| UNIUSDT | 13% | 15% | 28% | 0% |  |
| BCHUSDT | 12% | 14% | 28% | 0% |  |
