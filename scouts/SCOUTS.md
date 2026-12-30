# UpScout / DownScout (hourly candles, 24-hour horizon) — forward record

Updated 2026-12-30 22:01 UTC. Predictions so far: 8389; scored (horizon passed): 7668. Current models trained to 2026-12-01; historical rows may use earlier models. Every prediction is written before its outcome is known. Information only: no bot trades these.

| Scout | forward AUC | flagged calls | hit rate when flagged | base rate | paper P&L of flags after costs |
|---|---|---|---|---|---|
| UpScout | 0.565 | 61 | 13.1% | 6.9% | -1 bp/trade |
| DownScout | 0.666 | 94 | 9.6% | 16.1% | -136 bp/trade |

Skill is real only if forward AUC stays above 0.55 and flagged hit rates stay above the base rate over hundreds of scored calls (history: UpScout AUC 0.61, DownScout 0.57 in 2025–26).

## What it said, and what came

| Scout | it said | it came | scored |
|---|---|---|---|
| UpScout | up to 10% | 2.7% | 1879 |
| UpScout | 10% to 20% | 8.5% | 4779 |
| UpScout | 20% to 30% | 7.1% | 975 |
| DownScout | up to 10% | 7.8% | 2352 |
| DownScout | 10% to 20% | 18.6% | 4663 |
| DownScout | 20% to 30% | 31.6% | 585 |

## Latest call (2026-12-30T21:00 UTC)

| coin | says up move 24h | says down move 24h | says trend turns up | says trend turns down | flags |
|---|---|---|---|---|---|
| ETCUSDT | 40% | 19% | 38% | 0% | UP |
| DOGEUSDT | 33% | 18% | 40% | 0% | UP |
| LINKUSDT | 29% | 18% | 38% | 0% | UP |
| SUIUSDT | 27% | 18% | 36% | 0% |  |
| APTUSDT | 27% | 19% | 32% | 0% |  |
| AVAXUSDT | 25% | 19% | 33% | 0% |  |
| ARBUSDT | 24% | 19% | 30% | 0% |  |
| XLMUSDT | 23% | 19% | 34% | 0% |  |
| LTCUSDT | 23% | 19% | 31% | 0% |  |
| ADAUSDT | 23% | 17% | 33% | 0% |  |
| XRPUSDT | 23% | 17% | 36% | 0% |  |
| TRXUSDT | 22% | 19% | 0% | 34% |  |
| ATOMUSDT | 21% | 18% | 33% | 0% |  |
| SEIUSDT | 20% | 16% | 37% | 0% |  |
| HBARUSDT | 19% | 19% | 34% | 0% |  |
| BCHUSDT | 19% | 17% | 0% | 27% |  |
| UNIUSDT | 19% | 18% | 0% | 29% |  |
| 1000PEPEUSDT | 19% | 17% | 0% | 32% |  |
| SOLUSDT | 18% | 18% | 33% | 0% |  |
| NEARUSDT | 18% | 17% | 0% | 28% |  |
| INJUSDT | 18% | 16% | 36% | 0% |  |
| BNBUSDT | 18% | 18% | 30% | 0% |  |
| TIAUSDT | 17% | 18% | 24% | 0% |  |
| AAVEUSDT | 16% | 17% | 0% | 26% |  |
| DOTUSDT | 16% | 16% | 31% | 0% |  |
| FILUSDT | 16% | 18% | 23% | 0% |  |
| OPUSDT | 16% | 17% | 0% | 30% |  |
| BTCUSDT | 14% | 19% | 25% | 0% |  |
| ETHUSDT | 14% | 17% | 25% | 0% |  |
| WIFUSDT | 13% | 16% | 26% | 0% |  |
