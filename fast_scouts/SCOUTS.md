# Fast scouts (15-minute candles, 4-hour horizon) — forward record

Updated 2026-12-28 04:01 UTC. Predictions so far: 7031; scored (horizon passed): 6881. Current models trained to 2026-11-03; historical rows may use earlier models. Every prediction is written before its outcome is known. Information only: no bot trades these.


Prospective paper markouts: prospective_fastup_summary.json (separate hashed model cohorts; no real fills).
| Scout | forward AUC | flagged calls | hit rate when flagged | base rate | paper P&L of flags after costs |
|---|---|---|---|---|---|
| UpScout | 0.594 | 186 | 20.4% | 10.7% | -45 bp/trade |
| DownScout | 0.698 | 113 | 44.2% | 17.0% | -15 bp/trade |

Skill is real only if forward AUC stays above 0.55 and flagged hit rates stay above the base rate over hundreds of scored calls (history: UpScout AUC 0.61, DownScout 0.57 in 2025–26).

## What it said, and what came

| Scout | it said | it came | scored |
|---|---|---|---|
| UpScout | up to 10% | 8.0% | 3306 |
| UpScout | 10% to 20% | 12.4% | 3171 |
| UpScout | 20% to 30% | 21.2% | 335 |
| DownScout | up to 10% | 9.7% | 3207 |
| DownScout | 10% to 20% | 19.3% | 3034 |
| DownScout | 20% to 30% | 43.9% | 611 |

## Latest call (2026-12-28T03:45 UTC)

| coin | says up move 4h | says down move 4h | says trend turns up | says trend turns down | flags |
|---|---|---|---|---|---|
| TRXUSDT | 23% | 15% | 35% | 0% |  |
| XLMUSDT | 19% | 16% | 34% | 0% |  |
| ATOMUSDT | 17% | 17% | 31% | 0% |  |
| DOGEUSDT | 17% | 16% | 31% | 0% |  |
| ARBUSDT | 16% | 15% | 31% | 0% |  |
| AAVEUSDT | 16% | 13% | 27% | 0% |  |
| XRPUSDT | 16% | 16% | 31% | 0% |  |
| 1000PEPEUSDT | 15% | 13% | 29% | 0% |  |
| NEARUSDT | 15% | 14% | 27% | 0% |  |
| WIFUSDT | 15% | 14% | 29% | 0% |  |
| TIAUSDT | 15% | 15% | 29% | 0% |  |
| BNBUSDT | 15% | 17% | 30% | 0% |  |
| BCHUSDT | 15% | 15% | 29% | 0% |  |
| SUIUSDT | 15% | 15% | 29% | 0% |  |
| HBARUSDT | 15% | 16% | 28% | 0% |  |
| OPUSDT | 15% | 13% | 30% | 0% |  |
| AVAXUSDT | 14% | 15% | 31% | 0% |  |
| ETCUSDT | 14% | 15% | 30% | 0% |  |
| FILUSDT | 14% | 16% | 27% | 0% |  |
| SEIUSDT | 14% | 14% | 30% | 0% |  |
| ADAUSDT | 13% | 15% | 28% | 0% |  |
| ETHUSDT | 13% | 15% | 28% | 0% |  |
| UNIUSDT | 13% | 13% | 26% | 0% |  |
| SOLUSDT | 13% | 14% | 29% | 0% |  |
| BTCUSDT | 13% | 16% | 29% | 0% |  |
| DOTUSDT | 13% | 13% | 27% | 0% |  |
| APTUSDT | 13% | 16% | 26% | 0% |  |
| INJUSDT | 12% | 14% | 27% | 0% |  |
| LTCUSDT | 11% | 14% | 25% | 0% |  |
| LINKUSDT | 11% | 14% | 27% | 0% |  |
