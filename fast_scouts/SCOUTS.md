# Fast scouts (15-minute candles, 4-hour horizon) — forward record

Updated 2026-12-28 17:01 UTC. Predictions so far: 7451; scored (horizon passed): 7271. Current models trained to 2026-11-03; historical rows may use earlier models. Every prediction is written before its outcome is known. Information only: no bot trades these.


Prospective paper markouts: prospective_fastup_summary.json (separate hashed model cohorts; no real fills).
| Scout | forward AUC | flagged calls | hit rate when flagged | base rate | paper P&L of flags after costs |
|---|---|---|---|---|---|
| UpScout | 0.577 | 205 | 20.0% | 10.2% | -39 bp/trade |
| DownScout | 0.693 | 114 | 43.9% | 17.7% | -15 bp/trade |

Skill is real only if forward AUC stays above 0.55 and flagged hit rates stay above the base rate over hundreds of scored calls (history: UpScout AUC 0.61, DownScout 0.57 in 2025–26).

## What it said, and what came

| Scout | it said | it came | scored |
|---|---|---|---|
| UpScout | up to 10% | 8.0% | 3306 |
| UpScout | 10% to 20% | 11.3% | 3485 |
| UpScout | 20% to 30% | 19.0% | 411 |
| DownScout | up to 10% | 9.7% | 3208 |
| DownScout | 10% to 20% | 20.5% | 3411 |
| DownScout | 20% to 30% | 43.7% | 623 |

## Latest call (2026-12-28T16:45 UTC)

| coin | says up move 4h | says down move 4h | says trend turns up | says trend turns down | flags |
|---|---|---|---|---|---|
| LTCUSDT | 21% | 23% | 34% | 0% |  |
| BCHUSDT | 20% | 17% | 32% | 0% |  |
| XLMUSDT | 20% | 20% | 34% | 0% |  |
| TRXUSDT | 20% | 17% | 29% | 0% |  |
| WIFUSDT | 18% | 16% | 34% | 0% |  |
| ATOMUSDT | 18% | 17% | 32% | 0% |  |
| ARBUSDT | 18% | 17% | 26% | 0% |  |
| FILUSDT | 18% | 18% | 30% | 0% |  |
| HBARUSDT | 18% | 19% | 30% | 0% |  |
| XRPUSDT | 18% | 18% | 33% | 0% |  |
| TIAUSDT | 17% | 15% | 31% | 0% |  |
| OPUSDT | 17% | 16% | 31% | 0% |  |
| ADAUSDT | 17% | 16% | 34% | 0% |  |
| SOLUSDT | 17% | 16% | 28% | 0% |  |
| LINKUSDT | 17% | 16% | 29% | 0% |  |
| BNBUSDT | 17% | 16% | 0% | 30% |  |
| SUIUSDT | 17% | 17% | 29% | 0% |  |
| INJUSDT | 17% | 15% | 25% | 0% |  |
| SEIUSDT | 16% | 18% | 32% | 0% |  |
| 1000PEPEUSDT | 16% | 15% | 33% | 0% |  |
| ETCUSDT | 16% | 18% | 32% | 0% |  |
| AVAXUSDT | 16% | 15% | 31% | 0% |  |
| ETHUSDT | 16% | 16% | 0% | 29% |  |
| DOGEUSDT | 16% | 15% | 29% | 0% |  |
| BTCUSDT | 16% | 16% | 0% | 31% |  |
| APTUSDT | 15% | 16% | 31% | 0% |  |
| DOTUSDT | 14% | 14% | 28% | 0% |  |
| AAVEUSDT | 13% | 15% | 28% | 0% |  |
| UNIUSDT | 13% | 13% | 0% | 27% |  |
| NEARUSDT | 11% | 13% | 26% | 28% |  |
