# UpScout / DownScout (hourly candles, 24-hour horizon) — forward record

Updated 2026-12-30 21:25 UTC. Predictions so far: 8359; scored (horizon passed): 7638. Current models trained to 2026-12-01; historical rows may use earlier models. Every prediction is written before its outcome is known. Information only: no bot trades these.

| Scout | forward AUC | flagged calls | hit rate when flagged | base rate | paper P&L of flags after costs |
|---|---|---|---|---|---|
| UpScout | 0.566 | 61 | 13.1% | 6.9% | -1 bp/trade |
| DownScout | 0.667 | 94 | 9.6% | 16.2% | -136 bp/trade |

Skill is real only if forward AUC stays above 0.55 and flagged hit rates stay above the base rate over hundreds of scored calls (history: UpScout AUC 0.61, DownScout 0.57 in 2025–26).

## What it said, and what came

| Scout | it said | it came | scored |
|---|---|---|---|
| UpScout | up to 10% | 2.7% | 1879 |
| UpScout | 10% to 20% | 8.5% | 4757 |
| UpScout | 20% to 30% | 7.1% | 967 |
| DownScout | up to 10% | 7.8% | 2352 |
| DownScout | 10% to 20% | 18.7% | 4635 |
| DownScout | 20% to 30% | 31.7% | 583 |

## Latest call (2026-12-30T20:00 UTC)

| coin | says up move 24h | says down move 24h | says trend turns up | says trend turns down | flags |
|---|---|---|---|---|---|
| ETCUSDT | 30% | 16% | 36% | 0% | UP |
| LINKUSDT | 28% | 16% | 36% | 0% |  |
| DOGEUSDT | 26% | 15% | 32% | 0% |  |
| SEIUSDT | 23% | 16% | 0% | 26% |  |
| 1000PEPEUSDT | 23% | 17% | 0% | 27% |  |
| ADAUSDT | 20% | 16% | 36% | 0% |  |
| SUIUSDT | 20% | 17% | 27% | 0% |  |
| TRXUSDT | 20% | 17% | 0% | 31% |  |
| AVAXUSDT | 20% | 16% | 28% | 0% |  |
| APTUSDT | 20% | 16% | 28% | 0% |  |
| NEARUSDT | 19% | 17% | 0% | 30% |  |
| HBARUSDT | 19% | 17% | 29% | 0% |  |
| ARBUSDT | 19% | 17% | 26% | 0% |  |
| FILUSDT | 17% | 17% | 0% | 29% |  |
| XRPUSDT | 17% | 15% | 28% | 0% |  |
| UNIUSDT | 17% | 17% | 0% | 30% |  |
| ATOMUSDT | 17% | 18% | 0% | 27% |  |
| BNBUSDT | 17% | 15% | 28% | 0% |  |
| SOLUSDT | 17% | 17% | 31% | 0% |  |
| LTCUSDT | 17% | 15% | 28% | 0% |  |
| INJUSDT | 16% | 15% | 33% | 0% |  |
| DOTUSDT | 16% | 17% | 29% | 0% |  |
| XLMUSDT | 16% | 22% | 25% | 0% |  |
| AAVEUSDT | 15% | 15% | 0% | 30% |  |
| BCHUSDT | 15% | 17% | 0% | 25% |  |
| TIAUSDT | 14% | 15% | 23% | 0% |  |
| ETHUSDT | 14% | 16% | 0% | 27% |  |
| OPUSDT | 14% | 16% | 0% | 33% |  |
| WIFUSDT | 13% | 15% | 26% | 0% |  |
| BTCUSDT | 13% | 16% | 0% | 25% |  |
