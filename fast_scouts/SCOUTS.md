# Fast scouts (15-minute candles, 4-hour horizon) — forward record

Updated 2026-12-30 18:01 UTC. Predictions so far: 9131; scored (horizon passed): 8981. Current models trained to 2026-11-03; historical rows may use earlier models. Every prediction is written before its outcome is known. Information only: no bot trades these.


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

## Latest call (2026-12-30T17:45 UTC)

| coin | says up move 4h | says down move 4h | says trend turns up | says trend turns down | flags |
|---|---|---|---|---|---|
| XRPUSDT | 19% | 17% | 35% | 0% |  |
| XLMUSDT | 19% | 16% | 34% | 0% |  |
| SOLUSDT | 18% | 16% | 32% | 0% |  |
| DOTUSDT | 18% | 14% | 32% | 0% |  |
| BTCUSDT | 18% | 15% | 32% | 0% |  |
| AVAXUSDT | 18% | 14% | 33% | 0% |  |
| DOGEUSDT | 18% | 14% | 33% | 0% |  |
| ETHUSDT | 17% | 14% | 33% | 0% |  |
| TRXUSDT | 17% | 13% | 0% | 23% |  |
| ETCUSDT | 16% | 14% | 32% | 0% |  |
| BNBUSDT | 16% | 14% | 32% | 0% |  |
| LINKUSDT | 16% | 12% | 32% | 0% |  |
| 1000PEPEUSDT | 15% | 15% | 30% | 0% |  |
| SUIUSDT | 15% | 13% | 31% | 0% |  |
| ARBUSDT | 15% | 13% | 31% | 0% |  |
| TIAUSDT | 15% | 12% | 31% | 0% |  |
| AAVEUSDT | 15% | 12% | 30% | 0% |  |
| HBARUSDT | 15% | 13% | 30% | 0% |  |
| SEIUSDT | 15% | 11% | 31% | 0% |  |
| BCHUSDT | 14% | 11% | 31% | 0% |  |
| FILUSDT | 14% | 11% | 30% | 0% |  |
| ATOMUSDT | 14% | 13% | 28% | 0% |  |
| ADAUSDT | 14% | 12% | 30% | 0% |  |
| INJUSDT | 14% | 10% | 29% | 0% |  |
| LTCUSDT | 14% | 11% | 31% | 0% |  |
| UNIUSDT | 13% | 12% | 0% | 27% |  |
| APTUSDT | 13% | 12% | 29% | 0% |  |
| OPUSDT | 13% | 10% | 30% | 0% |  |
| NEARUSDT | 12% | 11% | 30% | 0% |  |
| WIFUSDT | 8% | 9% | 22% | 0% |  |
