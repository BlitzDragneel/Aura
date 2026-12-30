# UpScout / DownScout (hourly candles, 24-hour horizon) — forward record

Updated 2026-12-30 19:01 UTC. Predictions so far: 8299; scored (horizon passed): 7578. Current models trained to 2026-12-01; historical rows may use earlier models. Every prediction is written before its outcome is known. Information only: no bot trades these.

| Scout | forward AUC | flagged calls | hit rate when flagged | base rate | paper P&L of flags after costs |
|---|---|---|---|---|---|
| UpScout | 0.567 | 61 | 13.1% | 6.9% | -1 bp/trade |
| DownScout | 0.667 | 94 | 9.6% | 16.3% | -136 bp/trade |

Skill is real only if forward AUC stays above 0.55 and flagged hit rates stay above the base rate over hundreds of scored calls (history: UpScout AUC 0.61, DownScout 0.57 in 2025–26).

## What it said, and what came

| Scout | it said | it came | scored |
|---|---|---|---|
| UpScout | up to 10% | 2.7% | 1879 |
| UpScout | 10% to 20% | 8.5% | 4702 |
| UpScout | 20% to 30% | 7.2% | 962 |
| DownScout | up to 10% | 7.8% | 2352 |
| DownScout | 10% to 20% | 18.9% | 4575 |
| DownScout | 20% to 30% | 31.7% | 583 |

## Latest call (2026-12-30T18:00 UTC)

| coin | says up move 24h | says down move 24h | says trend turns up | says trend turns down | flags |
|---|---|---|---|---|---|
| ETCUSDT | 31% | 17% | 0% | 32% | UP |
| LINKUSDT | 27% | 17% | 0% | 28% |  |
| DOGEUSDT | 27% | 17% | 0% | 25% |  |
| APTUSDT | 24% | 19% | 0% | 28% |  |
| 1000PEPEUSDT | 23% | 17% | 0% | 27% |  |
| SEIUSDT | 23% | 17% | 0% | 31% |  |
| SUIUSDT | 23% | 18% | 0% | 30% |  |
| ADAUSDT | 22% | 17% | 0% | 30% |  |
| AVAXUSDT | 20% | 18% | 0% | 33% |  |
| ATOMUSDT | 20% | 17% | 0% | 32% |  |
| TRXUSDT | 20% | 18% | 0% | 33% |  |
| XLMUSDT | 20% | 20% | 25% | 0% |  |
| INJUSDT | 19% | 16% | 0% | 30% |  |
| ARBUSDT | 19% | 17% | 0% | 36% |  |
| HBARUSDT | 19% | 20% | 0% | 29% |  |
| DOTUSDT | 18% | 18% | 0% | 32% |  |
| SOLUSDT | 18% | 17% | 0% | 29% |  |
| FILUSDT | 18% | 16% | 0% | 31% |  |
| XRPUSDT | 17% | 17% | 28% | 0% |  |
| AAVEUSDT | 17% | 16% | 0% | 27% |  |
| BCHUSDT | 17% | 17% | 0% | 31% |  |
| LTCUSDT | 17% | 18% | 0% | 31% |  |
| TIAUSDT | 16% | 16% | 0% | 29% |  |
| NEARUSDT | 16% | 16% | 0% | 29% |  |
| UNIUSDT | 16% | 16% | 0% | 32% |  |
| BNBUSDT | 16% | 17% | 0% | 25% |  |
| WIFUSDT | 16% | 15% | 28% | 0% |  |
| OPUSDT | 15% | 15% | 0% | 30% |  |
| ETHUSDT | 15% | 17% | 0% | 31% |  |
| BTCUSDT | 14% | 18% | 0% | 30% |  |
