# Fast scouts (15-minute candles, 4-hour horizon) — forward record

Updated 2026-12-29 16:01 UTC. Predictions so far: 8231; scored (horizon passed): 8081. Current models trained to 2026-11-03; historical rows may use earlier models. Every prediction is written before its outcome is known. Information only: no bot trades these.


Prospective paper markouts: prospective_fastup_summary.json (separate hashed model cohorts; no real fills).
| Scout | forward AUC | flagged calls | hit rate when flagged | base rate | paper P&L of flags after costs |
|---|---|---|---|---|---|
| UpScout | 0.573 | 208 | 19.7% | 10.7% | -38 bp/trade |
| DownScout | 0.668 | 117 | 42.7% | 16.9% | -15 bp/trade |

Skill is real only if forward AUC stays above 0.55 and flagged hit rates stay above the base rate over hundreds of scored calls (history: UpScout AUC 0.61, DownScout 0.57 in 2025–26).

## What it said, and what came

| Scout | it said | it came | scored |
|---|---|---|---|
| UpScout | up to 10% | 8.0% | 3430 |
| UpScout | 10% to 20% | 12.0% | 4151 |
| UpScout | 20% to 30% | 19.0% | 431 |
| DownScout | up to 10% | 10.3% | 3285 |
| DownScout | 10% to 20% | 18.4% | 4095 |
| DownScout | 20% to 30% | 40.8% | 671 |

## Latest call (2026-12-29T15:45 UTC)

| coin | says up move 4h | says down move 4h | says trend turns up | says trend turns down | flags |
|---|---|---|---|---|---|
| FILUSDT | 17% | 18% | 0% | 30% |  |
| TRXUSDT | 16% | 14% | 0% | 28% |  |
| TIAUSDT | 16% | 18% | 28% | 0% |  |
| DOGEUSDT | 15% | 18% | 28% | 0% |  |
| HBARUSDT | 15% | 15% | 27% | 0% |  |
| SEIUSDT | 15% | 15% | 30% | 0% |  |
| XRPUSDT | 15% | 15% | 30% | 0% |  |
| WIFUSDT | 15% | 17% | 0% | 29% |  |
| ATOMUSDT | 15% | 16% | 29% | 0% |  |
| OPUSDT | 15% | 16% | 29% | 0% |  |
| ETHUSDT | 15% | 16% | 28% | 0% |  |
| ADAUSDT | 15% | 16% | 28% | 0% |  |
| ETCUSDT | 15% | 16% | 29% | 0% |  |
| BTCUSDT | 14% | 15% | 28% | 0% |  |
| SUIUSDT | 14% | 15% | 28% | 0% |  |
| NEARUSDT | 14% | 13% | 28% | 0% |  |
| SOLUSDT | 13% | 14% | 0% | 31% |  |
| INJUSDT | 13% | 13% | 27% | 0% |  |
| 1000PEPEUSDT | 13% | 14% | 27% | 0% |  |
| BNBUSDT | 13% | 15% | 29% | 0% |  |
| LTCUSDT | 13% | 13% | 0% | 28% |  |
| AVAXUSDT | 13% | 15% | 28% | 0% |  |
| APTUSDT | 13% | 14% | 27% | 0% |  |
| DOTUSDT | 12% | 13% | 0% | 25% |  |
| ARBUSDT | 12% | 14% | 25% | 0% |  |
| LINKUSDT | 12% | 13% | 26% | 0% |  |
| UNIUSDT | 12% | 13% | 25% | 0% |  |
| XLMUSDT | 12% | 14% | 27% | 0% |  |
| AAVEUSDT | 12% | 11% | 25% | 0% |  |
| BCHUSDT | 12% | 15% | 26% | 0% |  |
