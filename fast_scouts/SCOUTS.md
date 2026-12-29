# Fast scouts (15-minute candles, 4-hour horizon) — forward record

Updated 2026-12-29 14:01 UTC. Predictions so far: 8171; scored (horizon passed): 8021. Current models trained to 2026-11-03; historical rows may use earlier models. Every prediction is written before its outcome is known. Information only: no bot trades these.


Prospective paper markouts: prospective_fastup_summary.json (separate hashed model cohorts; no real fills).
| Scout | forward AUC | flagged calls | hit rate when flagged | base rate | paper P&L of flags after costs |
|---|---|---|---|---|---|
| UpScout | 0.575 | 207 | 19.8% | 10.7% | -38 bp/trade |
| DownScout | 0.671 | 117 | 42.7% | 17.0% | -15 bp/trade |

Skill is real only if forward AUC stays above 0.55 and flagged hit rates stay above the base rate over hundreds of scored calls (history: UpScout AUC 0.61, DownScout 0.57 in 2025–26).

## What it said, and what came

| Scout | it said | it came | scored |
|---|---|---|---|
| UpScout | up to 10% | 8.0% | 3430 |
| UpScout | 10% to 20% | 12.1% | 4093 |
| UpScout | 20% to 30% | 18.9% | 429 |
| DownScout | up to 10% | 10.3% | 3285 |
| DownScout | 10% to 20% | 18.6% | 4037 |
| DownScout | 20% to 30% | 41.0% | 669 |

## Latest call (2026-12-29T13:45 UTC)

| coin | says up move 4h | says down move 4h | says trend turns up | says trend turns down | flags |
|---|---|---|---|---|---|
| TRXUSDT | 22% | 23% | 33% | 0% |  |
| SEIUSDT | 19% | 19% | 34% | 0% |  |
| TIAUSDT | 19% | 19% | 0% | 33% |  |
| FILUSDT | 18% | 20% | 0% | 32% |  |
| XRPUSDT | 18% | 21% | 30% | 0% |  |
| DOTUSDT | 18% | 20% | 30% | 0% |  |
| APTUSDT | 17% | 19% | 0% | 32% |  |
| SUIUSDT | 17% | 18% | 30% | 0% |  |
| OPUSDT | 17% | 21% | 0% | 33% |  |
| ADAUSDT | 17% | 20% | 30% | 0% |  |
| DOGEUSDT | 17% | 21% | 31% | 0% |  |
| WIFUSDT | 17% | 19% | 0% | 31% |  |
| AVAXUSDT | 17% | 21% | 31% | 0% |  |
| UNIUSDT | 17% | 18% | 28% | 0% |  |
| ATOMUSDT | 17% | 20% | 29% | 0% |  |
| 1000PEPEUSDT | 16% | 19% | 0% | 31% |  |
| HBARUSDT | 16% | 19% | 29% | 0% |  |
| NEARUSDT | 16% | 16% | 0% | 27% |  |
| LTCUSDT | 16% | 19% | 0% | 30% |  |
| BTCUSDT | 16% | 21% | 27% | 0% |  |
| ETCUSDT | 16% | 20% | 0% | 31% |  |
| BNBUSDT | 15% | 22% | 27% | 0% |  |
| SOLUSDT | 15% | 19% | 29% | 0% |  |
| ETHUSDT | 15% | 21% | 27% | 0% |  |
| INJUSDT | 15% | 17% | 28% | 0% |  |
| AAVEUSDT | 15% | 18% | 27% | 0% |  |
| LINKUSDT | 15% | 18% | 28% | 0% |  |
| XLMUSDT | 14% | 21% | 26% | 0% |  |
| ARBUSDT | 14% | 20% | 27% | 0% |  |
| BCHUSDT | 14% | 19% | 26% | 0% |  |
