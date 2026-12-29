# UpScout / DownScout (hourly candles, 24-hour horizon) — forward record

Updated 2026-12-29 19:01 UTC. Predictions so far: 7579; scored (horizon passed): 6858. Current models trained to 2026-12-01; historical rows may use earlier models. Every prediction is written before its outcome is known. Information only: no bot trades these.

| Scout | forward AUC | flagged calls | hit rate when flagged | base rate | paper P&L of flags after costs |
|---|---|---|---|---|---|
| UpScout | 0.577 | 53 | 15.1% | 6.5% | +3 bp/trade |
| DownScout | 0.674 | 94 | 9.6% | 17.5% | -136 bp/trade |

Skill is real only if forward AUC stays above 0.55 and flagged hit rates stay above the base rate over hundreds of scored calls (history: UpScout AUC 0.61, DownScout 0.57 in 2025–26).

## What it said, and what came

| Scout | it said | it came | scored |
|---|---|---|---|
| UpScout | up to 10% | 2.7% | 1879 |
| UpScout | 10% to 20% | 8.0% | 4142 |
| UpScout | 20% to 30% | 7.8% | 804 |
| DownScout | up to 10% | 7.8% | 2349 |
| DownScout | 10% to 20% | 21.5% | 3861 |
| DownScout | 20% to 30% | 31.7% | 580 |

## Latest call (2026-12-29T18:00 UTC)

| coin | says up move 24h | says down move 24h | says trend turns up | says trend turns down | flags |
|---|---|---|---|---|---|
| WIFUSDT | 24% | 16% | 0% | 27% |  |
| TRXUSDT | 23% | 19% | 0% | 27% |  |
| ETCUSDT | 20% | 15% | 33% | 0% |  |
| FILUSDT | 19% | 14% | 0% | 23% |  |
| LTCUSDT | 19% | 15% | 0% | 33% |  |
| LINKUSDT | 18% | 14% | 32% | 0% |  |
| XLMUSDT | 18% | 15% | 29% | 0% |  |
| APTUSDT | 18% | 14% | 34% | 0% |  |
| TIAUSDT | 18% | 13% | 27% | 0% |  |
| NEARUSDT | 18% | 16% | 0% | 26% |  |
| SEIUSDT | 17% | 14% | 39% | 0% |  |
| AVAXUSDT | 17% | 16% | 32% | 0% |  |
| ARBUSDT | 16% | 14% | 27% | 0% |  |
| ADAUSDT | 16% | 14% | 32% | 0% |  |
| DOGEUSDT | 16% | 14% | 31% | 0% |  |
| OPUSDT | 16% | 16% | 29% | 0% |  |
| SUIUSDT | 15% | 14% | 32% | 0% |  |
| 1000PEPEUSDT | 15% | 18% | 32% | 0% |  |
| UNIUSDT | 14% | 15% | 27% | 0% |  |
| ATOMUSDT | 14% | 14% | 28% | 0% |  |
| SOLUSDT | 14% | 16% | 25% | 0% |  |
| HBARUSDT | 14% | 14% | 30% | 0% |  |
| XRPUSDT | 14% | 15% | 27% | 0% |  |
| AAVEUSDT | 13% | 14% | 27% | 0% |  |
| DOTUSDT | 13% | 14% | 26% | 0% |  |
| BNBUSDT | 13% | 16% | 26% | 0% |  |
| BTCUSDT | 13% | 15% | 24% | 0% |  |
| INJUSDT | 13% | 15% | 30% | 0% |  |
| ETHUSDT | 13% | 15% | 27% | 0% |  |
| BCHUSDT | 12% | 14% | 27% | 0% |  |
