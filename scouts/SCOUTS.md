# UpScout / DownScout (hourly candles, 24-hour horizon) — forward record

Updated 2026-12-29 22:01 UTC. Predictions so far: 7669; scored (horizon passed): 6948. Current models trained to 2026-12-01; historical rows may use earlier models. Every prediction is written before its outcome is known. Information only: no bot trades these.

| Scout | forward AUC | flagged calls | hit rate when flagged | base rate | paper P&L of flags after costs |
|---|---|---|---|---|---|
| UpScout | 0.577 | 53 | 15.1% | 6.6% | +3 bp/trade |
| DownScout | 0.674 | 94 | 9.6% | 17.3% | -136 bp/trade |

Skill is real only if forward AUC stays above 0.55 and flagged hit rates stay above the base rate over hundreds of scored calls (history: UpScout AUC 0.61, DownScout 0.57 in 2025–26).

## What it said, and what came

| Scout | it said | it came | scored |
|---|---|---|---|
| UpScout | up to 10% | 2.7% | 1879 |
| UpScout | 10% to 20% | 8.0% | 4218 |
| UpScout | 20% to 30% | 8.1% | 818 |
| DownScout | up to 10% | 7.8% | 2351 |
| DownScout | 10% to 20% | 21.0% | 3949 |
| DownScout | 20% to 30% | 31.7% | 580 |

## Latest call (2026-12-29T21:00 UTC)

| coin | says up move 24h | says down move 24h | says trend turns up | says trend turns down | flags |
|---|---|---|---|---|---|
| WIFUSDT | 25% | 23% | 0% | 30% |  |
| TRXUSDT | 24% | 22% | 0% | 30% |  |
| ETCUSDT | 22% | 14% | 33% | 0% |  |
| DOGEUSDT | 22% | 13% | 36% | 0% |  |
| SEIUSDT | 21% | 15% | 37% | 0% |  |
| XLMUSDT | 21% | 13% | 32% | 0% |  |
| ADAUSDT | 21% | 14% | 34% | 0% |  |
| APTUSDT | 21% | 15% | 32% | 0% |  |
| LINKUSDT | 20% | 14% | 35% | 0% |  |
| LTCUSDT | 19% | 13% | 0% | 27% |  |
| SUIUSDT | 19% | 14% | 32% | 0% |  |
| 1000PEPEUSDT | 19% | 14% | 29% | 0% |  |
| AVAXUSDT | 19% | 13% | 32% | 0% |  |
| XRPUSDT | 18% | 13% | 32% | 0% |  |
| FILUSDT | 18% | 15% | 0% | 24% |  |
| TIAUSDT | 17% | 14% | 33% | 0% |  |
| OPUSDT | 17% | 15% | 35% | 0% |  |
| ATOMUSDT | 17% | 14% | 30% | 0% |  |
| NEARUSDT | 17% | 17% | 0% | 30% |  |
| SOLUSDT | 17% | 16% | 27% | 0% |  |
| ETHUSDT | 16% | 15% | 28% | 0% |  |
| INJUSDT | 16% | 14% | 30% | 0% |  |
| BNBUSDT | 16% | 15% | 28% | 0% |  |
| HBARUSDT | 16% | 14% | 31% | 0% |  |
| ARBUSDT | 16% | 13% | 27% | 0% |  |
| DOTUSDT | 14% | 14% | 23% | 0% |  |
| BTCUSDT | 14% | 15% | 27% | 0% |  |
| BCHUSDT | 14% | 14% | 31% | 0% |  |
| AAVEUSDT | 13% | 15% | 26% | 0% |  |
| UNIUSDT | 13% | 16% | 26% | 0% |  |
