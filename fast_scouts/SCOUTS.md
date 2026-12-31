# Fast scouts (15-minute candles, 4-hour horizon) — forward record

Updated 2026-12-31 16:01 UTC. Predictions so far: 9881; scored (horizon passed): 9701. Current models trained to 2026-11-03; historical rows may use earlier models. Every prediction is written before its outcome is known. Information only: no bot trades these.


Prospective paper markouts: prospective_fastup_summary.json (separate hashed model cohorts; no real fills).
| Scout | forward AUC | flagged calls | hit rate when flagged | base rate | paper P&L of flags after costs |
|---|---|---|---|---|---|
| UpScout | 0.574 | 210 | 20.0% | 12.5% | -38 bp/trade |
| DownScout | 0.666 | 121 | 41.3% | 16.2% | -18 bp/trade |

Skill is real only if forward AUC stays above 0.55 and flagged hit rates stay above the base rate over hundreds of scored calls (history: UpScout AUC 0.61, DownScout 0.57 in 2025–26).

## What it said, and what came

| Scout | it said | it came | scored |
|---|---|---|---|
| UpScout | up to 10% | 8.9% | 3713 |
| UpScout | 10% to 20% | 14.4% | 5444 |
| UpScout | 20% to 30% | 19.4% | 475 |
| DownScout | up to 10% | 10.0% | 3756 |
| DownScout | 10% to 20% | 17.5% | 5167 |
| DownScout | 20% to 30% | 39.0% | 748 |

## Latest call (2026-12-31T15:45 UTC)

| coin | says up move 4h | says down move 4h | says trend turns up | says trend turns down | flags |
|---|---|---|---|---|---|
| SOLUSDT | 18% | 22% | 31% | 0% |  |
| LTCUSDT | 17% | 19% | 30% | 0% |  |
| XRPUSDT | 16% | 19% | 29% | 0% |  |
| XLMUSDT | 16% | 19% | 29% | 0% |  |
| BTCUSDT | 16% | 19% | 30% | 0% |  |
| AVAXUSDT | 16% | 19% | 28% | 0% |  |
| BNBUSDT | 16% | 18% | 30% | 0% |  |
| TRXUSDT | 16% | 16% | 0% | 22% |  |
| DOGEUSDT | 15% | 19% | 30% | 0% |  |
| 1000PEPEUSDT | 15% | 18% | 30% | 0% |  |
| HBARUSDT | 15% | 17% | 29% | 0% |  |
| LINKUSDT | 14% | 17% | 29% | 0% |  |
| ETHUSDT | 14% | 18% | 30% | 0% |  |
| SUIUSDT | 14% | 17% | 30% | 0% |  |
| ETCUSDT | 14% | 16% | 31% | 0% |  |
| ADAUSDT | 14% | 16% | 29% | 0% |  |
| ARBUSDT | 14% | 16% | 28% | 0% |  |
| APTUSDT | 13% | 17% | 28% | 0% |  |
| SEIUSDT | 13% | 15% | 29% | 0% |  |
| TIAUSDT | 13% | 18% | 29% | 0% |  |
| INJUSDT | 13% | 16% | 29% | 0% |  |
| DOTUSDT | 12% | 16% | 28% | 0% |  |
| AAVEUSDT | 12% | 16% | 29% | 0% |  |
| BCHUSDT | 12% | 15% | 29% | 0% |  |
| ATOMUSDT | 12% | 13% | 28% | 0% |  |
| OPUSDT | 12% | 16% | 27% | 0% |  |
| FILUSDT | 10% | 17% | 26% | 0% |  |
| UNIUSDT | 10% | 14% | 26% | 0% |  |
| WIFUSDT | 10% | 13% | 26% | 0% |  |
| NEARUSDT | 10% | 12% | 25% | 0% |  |
