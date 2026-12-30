# Fast scouts (15-minute candles, 4-hour horizon) — forward record

Updated 2026-12-30 16:01 UTC. Predictions so far: 9071; scored (horizon passed): 8921. Current models trained to 2026-11-03; historical rows may use earlier models. Every prediction is written before its outcome is known. Information only: no bot trades these.


Prospective paper markouts: prospective_fastup_summary.json (separate hashed model cohorts; no real fills).
| Scout | forward AUC | flagged calls | hit rate when flagged | base rate | paper P&L of flags after costs |
|---|---|---|---|---|---|
| UpScout | 0.560 | 210 | 20.0% | 11.2% | -38 bp/trade |
| DownScout | 0.660 | 121 | 41.3% | 15.8% | -18 bp/trade |

Skill is real only if forward AUC stays above 0.55 and flagged hit rates stay above the base rate over hundreds of scored calls (history: UpScout AUC 0.61, DownScout 0.57 in 2025–26).

## What it said, and what came

| Scout | it said | it came | scored |
|---|---|---|---|
| UpScout | up to 10% | 8.8% | 3589 |
| UpScout | 10% to 20% | 12.2% | 4817 |
| UpScout | 20% to 30% | 19.1% | 446 |
| DownScout | up to 10% | 9.9% | 3430 |
| DownScout | 10% to 20% | 16.6% | 4738 |
| DownScout | 20% to 30% | 38.5% | 723 |

## Latest call (2026-12-30T15:45 UTC)

| coin | says up move 4h | says down move 4h | says trend turns up | says trend turns down | flags |
|---|---|---|---|---|---|
| TRXUSDT | 19% | 14% | 0% | 28% |  |
| LINKUSDT | 19% | 17% | 28% | 0% |  |
| BTCUSDT | 18% | 15% | 0% | 28% |  |
| XRPUSDT | 18% | 16% | 32% | 0% |  |
| UNIUSDT | 18% | 19% | 0% | 33% |  |
| ATOMUSDT | 18% | 16% | 0% | 30% |  |
| HBARUSDT | 18% | 16% | 0% | 28% |  |
| ETHUSDT | 17% | 14% | 0% | 29% |  |
| AVAXUSDT | 17% | 14% | 31% | 0% |  |
| DOGEUSDT | 17% | 14% | 29% | 0% |  |
| SOLUSDT | 17% | 14% | 29% | 0% |  |
| ADAUSDT | 17% | 13% | 0% | 25% |  |
| ARBUSDT | 16% | 14% | 29% | 0% |  |
| APTUSDT | 16% | 13% | 28% | 0% |  |
| AAVEUSDT | 16% | 15% | 0% | 28% |  |
| SUIUSDT | 16% | 16% | 28% | 0% |  |
| 1000PEPEUSDT | 16% | 14% | 0% | 28% |  |
| SEIUSDT | 16% | 12% | 30% | 0% |  |
| OPUSDT | 16% | 14% | 0% | 28% |  |
| BCHUSDT | 15% | 13% | 0% | 26% |  |
| BNBUSDT | 15% | 13% | 30% | 0% |  |
| LTCUSDT | 15% | 13% | 28% | 24% |  |
| ETCUSDT | 15% | 12% | 27% | 0% |  |
| XLMUSDT | 15% | 14% | 29% | 0% |  |
| FILUSDT | 14% | 10% | 28% | 0% |  |
| NEARUSDT | 14% | 14% | 24% | 0% |  |
| INJUSDT | 14% | 11% | 27% | 0% |  |
| DOTUSDT | 13% | 10% | 29% | 0% |  |
| TIAUSDT | 12% | 9% | 27% | 0% |  |
| WIFUSDT | 11% | 11% | 24% | 0% |  |
