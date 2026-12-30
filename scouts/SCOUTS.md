# UpScout / DownScout (hourly candles, 24-hour horizon) — forward record

Updated 2026-12-30 00:01 UTC. Predictions so far: 7729; scored (horizon passed): 7008. Current models trained to 2026-12-01; historical rows may use earlier models. Every prediction is written before its outcome is known. Information only: no bot trades these.

| Scout | forward AUC | flagged calls | hit rate when flagged | base rate | paper P&L of flags after costs |
|---|---|---|---|---|---|
| UpScout | 0.575 | 53 | 15.1% | 6.6% | +3 bp/trade |
| DownScout | 0.674 | 94 | 9.6% | 17.2% | -136 bp/trade |

Skill is real only if forward AUC stays above 0.55 and flagged hit rates stay above the base rate over hundreds of scored calls (history: UpScout AUC 0.61, DownScout 0.57 in 2025–26).

## What it said, and what came

| Scout | it said | it came | scored |
|---|---|---|---|
| UpScout | up to 10% | 2.7% | 1879 |
| UpScout | 10% to 20% | 8.0% | 4265 |
| UpScout | 20% to 30% | 7.9% | 831 |
| DownScout | up to 10% | 7.8% | 2352 |
| DownScout | 10% to 20% | 20.8% | 4008 |
| DownScout | 20% to 30% | 31.7% | 580 |

## Latest call (2026-12-29T23:00 UTC)

| coin | says up move 24h | says down move 24h | says trend turns up | says trend turns down | flags |
|---|---|---|---|---|---|
| WIFUSDT | 23% | 26% | 0% | 33% |  |
| FILUSDT | 20% | 16% | 38% | 0% |  |
| DOGEUSDT | 19% | 14% | 29% | 0% |  |
| TRXUSDT | 19% | 22% | 0% | 29% |  |
| LINKUSDT | 19% | 15% | 29% | 0% |  |
| AVAXUSDT | 19% | 15% | 30% | 0% |  |
| ETCUSDT | 19% | 15% | 26% | 0% |  |
| SUIUSDT | 18% | 15% | 29% | 0% |  |
| ADAUSDT | 18% | 15% | 28% | 0% |  |
| SEIUSDT | 18% | 17% | 34% | 0% |  |
| LTCUSDT | 17% | 16% | 29% | 0% |  |
| APTUSDT | 17% | 16% | 26% | 0% |  |
| XLMUSDT | 17% | 14% | 25% | 0% |  |
| NEARUSDT | 17% | 19% | 0% | 31% |  |
| TIAUSDT | 16% | 15% | 29% | 0% |  |
| 1000PEPEUSDT | 16% | 14% | 28% | 0% |  |
| ATOMUSDT | 16% | 15% | 29% | 0% |  |
| ARBUSDT | 15% | 13% | 27% | 0% |  |
| INJUSDT | 15% | 16% | 26% | 0% |  |
| BNBUSDT | 15% | 15% | 27% | 0% |  |
| HBARUSDT | 15% | 15% | 29% | 0% |  |
| SOLUSDT | 14% | 17% | 24% | 0% |  |
| OPUSDT | 14% | 17% | 30% | 0% |  |
| DOTUSDT | 14% | 16% | 0% | 25% |  |
| XRPUSDT | 14% | 14% | 26% | 0% |  |
| BCHUSDT | 14% | 14% | 24% | 0% |  |
| AAVEUSDT | 13% | 17% | 26% | 0% |  |
| UNIUSDT | 13% | 16% | 24% | 0% |  |
| ETHUSDT | 13% | 14% | 26% | 0% |  |
| BTCUSDT | 12% | 15% | 25% | 0% |  |
