# UpScout / DownScout (hourly candles, 24-hour horizon) — forward record

Updated 2026-12-30 01:01 UTC. Predictions so far: 7759; scored (horizon passed): 7038. Current models trained to 2026-12-01; historical rows may use earlier models. Every prediction is written before its outcome is known. Information only: no bot trades these.

| Scout | forward AUC | flagged calls | hit rate when flagged | base rate | paper P&L of flags after costs |
|---|---|---|---|---|---|
| UpScout | 0.574 | 53 | 15.1% | 6.6% | +3 bp/trade |
| DownScout | 0.674 | 94 | 9.6% | 17.1% | -136 bp/trade |

Skill is real only if forward AUC stays above 0.55 and flagged hit rates stay above the base rate over hundreds of scored calls (history: UpScout AUC 0.61, DownScout 0.57 in 2025–26).

## What it said, and what came

| Scout | it said | it came | scored |
|---|---|---|---|
| UpScout | up to 10% | 2.7% | 1879 |
| UpScout | 10% to 20% | 8.0% | 4282 |
| UpScout | 20% to 30% | 7.8% | 844 |
| DownScout | up to 10% | 7.8% | 2352 |
| DownScout | 10% to 20% | 20.7% | 4038 |
| DownScout | 20% to 30% | 31.7% | 580 |

## Latest call (2026-12-30T00:00 UTC)

| coin | says up move 24h | says down move 24h | says trend turns up | says trend turns down | flags |
|---|---|---|---|---|---|
| ETCUSDT | 30% | 16% | 36% | 0% | UP |
| DOGEUSDT | 29% | 15% | 37% | 0% | UP |
| LINKUSDT | 28% | 16% | 36% | 0% |  |
| SUIUSDT | 26% | 17% | 35% | 0% |  |
| FILUSDT | 26% | 16% | 39% | 0% |  |
| NEARUSDT | 26% | 23% | 0% | 30% |  |
| 1000PEPEUSDT | 24% | 16% | 0% | 26% |  |
| APTUSDT | 24% | 17% | 31% | 0% |  |
| ADAUSDT | 24% | 17% | 33% | 0% |  |
| WIFUSDT | 24% | 21% | 0% | 31% |  |
| SEIUSDT | 23% | 17% | 36% | 0% |  |
| AVAXUSDT | 22% | 16% | 33% | 0% |  |
| INJUSDT | 21% | 17% | 32% | 0% |  |
| TIAUSDT | 21% | 15% | 29% | 0% |  |
| LTCUSDT | 20% | 18% | 32% | 0% |  |
| XLMUSDT | 20% | 18% | 31% | 0% |  |
| TRXUSDT | 19% | 18% | 0% | 26% |  |
| SOLUSDT | 19% | 16% | 31% | 0% |  |
| UNIUSDT | 18% | 17% | 26% | 0% |  |
| OPUSDT | 18% | 16% | 32% | 0% |  |
| HBARUSDT | 18% | 16% | 30% | 0% |  |
| DOTUSDT | 17% | 18% | 0% | 26% |  |
| ATOMUSDT | 17% | 18% | 30% | 0% |  |
| ARBUSDT | 17% | 15% | 27% | 0% |  |
| AAVEUSDT | 16% | 16% | 26% | 0% |  |
| BNBUSDT | 16% | 15% | 31% | 0% |  |
| XRPUSDT | 16% | 13% | 30% | 0% |  |
| ETHUSDT | 16% | 15% | 32% | 0% |  |
| BCHUSDT | 15% | 15% | 29% | 0% |  |
| BTCUSDT | 13% | 16% | 28% | 0% |  |
