# UpScout / DownScout (hourly candles, 24-hour horizon) — forward record

Updated 2026-12-29 18:01 UTC. Predictions so far: 7549; scored (horizon passed): 6828. Current models trained to 2026-12-01; historical rows may use earlier models. Every prediction is written before its outcome is known. Information only: no bot trades these.

| Scout | forward AUC | flagged calls | hit rate when flagged | base rate | paper P&L of flags after costs |
|---|---|---|---|---|---|
| UpScout | 0.577 | 53 | 15.1% | 6.5% | +3 bp/trade |
| DownScout | 0.674 | 94 | 9.6% | 17.6% | -136 bp/trade |

Skill is real only if forward AUC stays above 0.55 and flagged hit rates stay above the base rate over hundreds of scored calls (history: UpScout AUC 0.61, DownScout 0.57 in 2025–26).

## What it said, and what came

| Scout | it said | it came | scored |
|---|---|---|---|
| UpScout | up to 10% | 2.7% | 1879 |
| UpScout | 10% to 20% | 7.9% | 4115 |
| UpScout | 20% to 30% | 7.7% | 801 |
| DownScout | up to 10% | 7.8% | 2348 |
| DownScout | 10% to 20% | 21.7% | 3832 |
| DownScout | 20% to 30% | 31.7% | 580 |

## Latest call (2026-12-29T17:00 UTC)

| coin | says up move 24h | says down move 24h | says trend turns up | says trend turns down | flags |
|---|---|---|---|---|---|
| ETCUSDT | 23% | 17% | 34% | 0% |  |
| TIAUSDT | 22% | 14% | 0% | 25% |  |
| TRXUSDT | 21% | 19% | 0% | 25% |  |
| FILUSDT | 21% | 15% | 0% | 23% |  |
| WIFUSDT | 20% | 16% | 0% | 25% |  |
| SEIUSDT | 20% | 14% | 35% | 0% |  |
| XLMUSDT | 20% | 14% | 30% | 0% |  |
| LINKUSDT | 19% | 14% | 35% | 0% |  |
| APTUSDT | 19% | 14% | 33% | 0% |  |
| LTCUSDT | 19% | 16% | 0% | 27% |  |
| OPUSDT | 18% | 15% | 0% | 24% |  |
| DOGEUSDT | 18% | 14% | 32% | 0% |  |
| NEARUSDT | 18% | 15% | 0% | 26% |  |
| SUIUSDT | 18% | 14% | 34% | 0% |  |
| AVAXUSDT | 17% | 15% | 32% | 0% |  |
| UNIUSDT | 17% | 15% | 28% | 0% |  |
| ADAUSDT | 17% | 14% | 33% | 0% |  |
| ARBUSDT | 16% | 14% | 32% | 0% |  |
| AAVEUSDT | 16% | 14% | 29% | 0% |  |
| ATOMUSDT | 16% | 14% | 24% | 0% |  |
| XRPUSDT | 15% | 16% | 28% | 0% |  |
| 1000PEPEUSDT | 15% | 18% | 33% | 0% |  |
| INJUSDT | 14% | 15% | 33% | 0% |  |
| SOLUSDT | 14% | 16% | 26% | 0% |  |
| HBARUSDT | 14% | 14% | 32% | 0% |  |
| DOTUSDT | 13% | 14% | 29% | 0% |  |
| BCHUSDT | 13% | 14% | 27% | 0% |  |
| ETHUSDT | 13% | 15% | 27% | 0% |  |
| BTCUSDT | 12% | 15% | 24% | 0% |  |
| BNBUSDT | 12% | 14% | 26% | 0% |  |
