# Fast scouts (15-minute candles, 4-hour horizon) — forward record

Updated 2026-12-30 18:41 UTC. Predictions so far: 9161; scored (horizon passed): 8981. Current models trained to 2026-11-03; historical rows may use earlier models. Every prediction is written before its outcome is known. Information only: no bot trades these.


Prospective paper markouts: prospective_fastup_summary.json (separate hashed model cohorts; no real fills).
| Scout | forward AUC | flagged calls | hit rate when flagged | base rate | paper P&L of flags after costs |
|---|---|---|---|---|---|
| UpScout | 0.557 | 210 | 20.0% | 11.1% | -38 bp/trade |
| DownScout | 0.664 | 121 | 41.3% | 16.0% | -18 bp/trade |

Skill is real only if forward AUC stays above 0.55 and flagged hit rates stay above the base rate over hundreds of scored calls (history: UpScout AUC 0.61, DownScout 0.57 in 2025–26).

## What it said, and what came

| Scout | it said | it came | scored |
|---|---|---|---|
| UpScout | up to 10% | 8.8% | 3589 |
| UpScout | 10% to 20% | 12.1% | 4865 |
| UpScout | 20% to 30% | 18.6% | 458 |
| DownScout | up to 10% | 9.9% | 3430 |
| DownScout | 10% to 20% | 17.0% | 4783 |
| DownScout | 20% to 30% | 38.5% | 738 |

## Latest call (2026-12-30T18:15 UTC)

| coin | says up move 4h | says down move 4h | says trend turns up | says trend turns down | flags |
|---|---|---|---|---|---|
| ATOMUSDT | 19% | 15% | 32% | 0% |  |
| TRXUSDT | 19% | 12% | 33% | 0% |  |
| XRPUSDT | 17% | 14% | 35% | 0% |  |
| AVAXUSDT | 17% | 13% | 34% | 0% |  |
| ARBUSDT | 17% | 12% | 33% | 0% |  |
| ETHUSDT | 16% | 13% | 32% | 0% |  |
| XLMUSDT | 16% | 12% | 34% | 0% |  |
| BTCUSDT | 16% | 13% | 32% | 0% |  |
| SOLUSDT | 15% | 13% | 32% | 0% |  |
| SEIUSDT | 15% | 13% | 31% | 0% |  |
| LINKUSDT | 15% | 12% | 32% | 0% |  |
| DOGEUSDT | 15% | 12% | 31% | 0% |  |
| LTCUSDT | 14% | 11% | 32% | 0% |  |
| ETCUSDT | 14% | 12% | 32% | 0% |  |
| APTUSDT | 14% | 11% | 30% | 0% |  |
| SUIUSDT | 14% | 11% | 31% | 0% |  |
| HBARUSDT | 14% | 12% | 31% | 0% |  |
| BCHUSDT | 14% | 11% | 30% | 0% |  |
| DOTUSDT | 14% | 10% | 30% | 0% |  |
| 1000PEPEUSDT | 14% | 12% | 30% | 0% |  |
| AAVEUSDT | 13% | 10% | 30% | 0% |  |
| INJUSDT | 13% | 10% | 31% | 0% |  |
| BNBUSDT | 13% | 12% | 31% | 0% |  |
| UNIUSDT | 13% | 11% | 27% | 0% |  |
| ADAUSDT | 13% | 12% | 30% | 0% |  |
| NEARUSDT | 13% | 10% | 28% | 0% |  |
| OPUSDT | 13% | 9% | 30% | 0% |  |
| TIAUSDT | 13% | 9% | 31% | 0% |  |
| FILUSDT | 11% | 9% | 27% | 0% |  |
| WIFUSDT | 8% | 8% | 22% | 0% |  |
