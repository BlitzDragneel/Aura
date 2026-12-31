# UpScout / DownScout (hourly candles, 24-hour horizon) — forward record

Updated 2026-12-31 03:01 UTC. Predictions so far: 8539; scored (horizon passed): 7818. Current models trained to 2026-12-01; historical rows may use earlier models. Every prediction is written before its outcome is known. Information only: no bot trades these.

| Scout | forward AUC | flagged calls | hit rate when flagged | base rate | paper P&L of flags after costs |
|---|---|---|---|---|---|
| UpScout | 0.597 | 63 | 15.9% | 8.1% | +11 bp/trade |
| DownScout | 0.662 | 94 | 9.6% | 15.8% | -136 bp/trade |

Skill is real only if forward AUC stays above 0.55 and flagged hit rates stay above the base rate over hundreds of scored calls (history: UpScout AUC 0.61, DownScout 0.57 in 2025–26).

## What it said, and what came

| Scout | it said | it came | scored |
|---|---|---|---|
| UpScout | up to 10% | 2.7% | 1879 |
| UpScout | 10% to 20% | 9.7% | 4878 |
| UpScout | 20% to 30% | 10.0% | 1025 |
| DownScout | up to 10% | 7.8% | 2352 |
| DownScout | 10% to 20% | 18.0% | 4805 |
| DownScout | 20% to 30% | 31.2% | 593 |

## Latest call (2026-12-31T02:00 UTC)

| coin | says up move 24h | says down move 24h | says trend turns up | says trend turns down | flags |
|---|---|---|---|---|---|
| 1000PEPEUSDT | 27% | 14% | 0% | 31% |  |
| NEARUSDT | 26% | 14% | 0% | 26% |  |
| ADAUSDT | 25% | 14% | 0% | 31% |  |
| BCHUSDT | 24% | 16% | 0% | 33% |  |
| ATOMUSDT | 24% | 17% | 0% | 31% |  |
| LINKUSDT | 23% | 13% | 0% | 29% |  |
| TRXUSDT | 23% | 15% | 0% | 32% |  |
| SEIUSDT | 23% | 13% | 0% | 31% |  |
| DOTUSDT | 23% | 13% | 0% | 30% |  |
| LTCUSDT | 23% | 13% | 0% | 29% |  |
| OPUSDT | 23% | 11% | 0% | 30% |  |
| BNBUSDT | 22% | 16% | 0% | 31% |  |
| AAVEUSDT | 21% | 12% | 0% | 30% |  |
| APTUSDT | 21% | 11% | 28% | 0% |  |
| ETCUSDT | 21% | 12% | 0% | 29% |  |
| XLMUSDT | 21% | 15% | 31% | 0% |  |
| SUIUSDT | 20% | 13% | 26% | 0% |  |
| DOGEUSDT | 20% | 14% | 0% | 30% |  |
| AVAXUSDT | 20% | 13% | 0% | 31% |  |
| SOLUSDT | 20% | 15% | 0% | 34% |  |
| ARBUSDT | 19% | 11% | 0% | 29% |  |
| HBARUSDT | 19% | 12% | 0% | 31% |  |
| XRPUSDT | 19% | 13% | 0% | 31% |  |
| ETHUSDT | 19% | 16% | 0% | 31% |  |
| BTCUSDT | 19% | 16% | 0% | 31% |  |
| UNIUSDT | 19% | 12% | 0% | 26% |  |
| INJUSDT | 19% | 11% | 0% | 31% |  |
| WIFUSDT | 16% | 11% | 25% | 0% |  |
| FILUSDT | 16% | 12% | 0% | 29% |  |
| TIAUSDT | 16% | 12% | 0% | 33% |  |
