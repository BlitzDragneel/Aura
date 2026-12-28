# Fast scouts (15-minute candles, 4-hour horizon) — forward record

Updated 2026-12-28 06:01 UTC. Predictions so far: 7091; scored (horizon passed): 6941. Current models trained to 2026-11-03; historical rows may use earlier models. Every prediction is written before its outcome is known. Information only: no bot trades these.


Prospective paper markouts: prospective_fastup_summary.json (separate hashed model cohorts; no real fills).
| Scout | forward AUC | flagged calls | hit rate when flagged | base rate | paper P&L of flags after costs |
|---|---|---|---|---|---|
| UpScout | 0.590 | 187 | 20.3% | 10.6% | -46 bp/trade |
| DownScout | 0.700 | 113 | 44.2% | 17.2% | -15 bp/trade |

Skill is real only if forward AUC stays above 0.55 and flagged hit rates stay above the base rate over hundreds of scored calls (history: UpScout AUC 0.61, DownScout 0.57 in 2025–26).

## What it said, and what came

| Scout | it said | it came | scored |
|---|---|---|---|
| UpScout | up to 10% | 8.0% | 3306 |
| UpScout | 10% to 20% | 12.2% | 3213 |
| UpScout | 20% to 30% | 20.1% | 353 |
| DownScout | up to 10% | 9.7% | 3207 |
| DownScout | 10% to 20% | 19.8% | 3091 |
| DownScout | 20% to 30% | 44.0% | 614 |

## Latest call (2026-12-28T05:45 UTC)

| coin | says up move 4h | says down move 4h | says trend turns up | says trend turns down | flags |
|---|---|---|---|---|---|
| NEARUSDT | 18% | 14% | 30% | 0% |  |
| 1000PEPEUSDT | 18% | 13% | 0% | 25% |  |
| AAVEUSDT | 18% | 14% | 0% | 32% |  |
| TRXUSDT | 18% | 14% | 33% | 0% |  |
| ARBUSDT | 16% | 14% | 29% | 0% |  |
| LTCUSDT | 16% | 14% | 31% | 0% |  |
| DOTUSDT | 16% | 12% | 30% | 0% |  |
| OPUSDT | 14% | 15% | 28% | 0% |  |
| UNIUSDT | 14% | 12% | 25% | 0% |  |
| TIAUSDT | 14% | 11% | 28% | 0% |  |
| ETCUSDT | 13% | 15% | 27% | 0% |  |
| SEIUSDT | 13% | 14% | 28% | 0% |  |
| XLMUSDT | 13% | 14% | 26% | 0% |  |
| BCHUSDT | 13% | 13% | 27% | 0% |  |
| APTUSDT | 13% | 13% | 26% | 0% |  |
| SUIUSDT | 13% | 11% | 26% | 0% |  |
| FILUSDT | 13% | 12% | 24% | 0% |  |
| INJUSDT | 13% | 11% | 26% | 0% |  |
| SOLUSDT | 12% | 14% | 26% | 0% |  |
| ATOMUSDT | 12% | 13% | 26% | 0% |  |
| XRPUSDT | 12% | 12% | 27% | 0% |  |
| WIFUSDT | 12% | 13% | 24% | 0% |  |
| BNBUSDT | 12% | 15% | 25% | 0% |  |
| AVAXUSDT | 12% | 13% | 27% | 0% |  |
| ADAUSDT | 12% | 12% | 27% | 0% |  |
| DOGEUSDT | 11% | 13% | 24% | 0% |  |
| HBARUSDT | 11% | 11% | 25% | 0% |  |
| LINKUSDT | 11% | 13% | 23% | 0% |  |
| BTCUSDT | 10% | 13% | 23% | 0% |  |
| ETHUSDT | 10% | 13% | 23% | 0% |  |
