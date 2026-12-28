# UpScout / DownScout (hourly candles, 24-hour horizon) — forward record

Updated 2026-12-28 15:01 UTC. Predictions so far: 6739; scored (horizon passed): 6018. Current models trained to 2026-12-01; historical rows may use earlier models. Every prediction is written before its outcome is known. Information only: no bot trades these.

| Scout | forward AUC | flagged calls | hit rate when flagged | base rate | paper P&L of flags after costs |
|---|---|---|---|---|---|
| UpScout | 0.601 | 53 | 15.1% | 6.4% | +3 bp/trade |
| DownScout | 0.678 | 92 | 7.6% | 16.8% | -148 bp/trade |

Skill is real only if forward AUC stays above 0.55 and flagged hit rates stay above the base rate over hundreds of scored calls (history: UpScout AUC 0.61, DownScout 0.57 in 2025–26).

## What it said, and what came

| Scout | it said | it came | scored |
|---|---|---|---|
| UpScout | up to 10% | 2.7% | 1879 |
| UpScout | 10% to 20% | 8.0% | 3422 |
| UpScout | 20% to 30% | 8.0% | 684 |
| DownScout | up to 10% | 7.8% | 2347 |
| DownScout | 10% to 20% | 21.8% | 3108 |
| DownScout | 20% to 30% | 29.7% | 495 |

## Latest call (2026-12-28T14:00 UTC)

| coin | says up move 24h | says down move 24h | says trend turns up | says trend turns down | flags |
|---|---|---|---|---|---|
| TRXUSDT | 22% | 16% | 35% | 0% |  |
| SEIUSDT | 20% | 16% | 32% | 0% |  |
| DOTUSDT | 20% | 15% | 30% | 0% |  |
| ATOMUSDT | 19% | 17% | 29% | 0% |  |
| XLMUSDT | 19% | 17% | 31% | 0% |  |
| 1000PEPEUSDT | 18% | 17% | 34% | 0% |  |
| APTUSDT | 18% | 16% | 28% | 0% |  |
| BTCUSDT | 18% | 14% | 27% | 0% |  |
| AVAXUSDT | 18% | 17% | 31% | 0% |  |
| ARBUSDT | 17% | 13% | 27% | 0% |  |
| ADAUSDT | 17% | 16% | 27% | 0% |  |
| LINKUSDT | 17% | 17% | 32% | 0% |  |
| UNIUSDT | 16% | 12% | 30% | 0% |  |
| HBARUSDT | 16% | 17% | 30% | 0% |  |
| SUIUSDT | 16% | 19% | 27% | 0% |  |
| LTCUSDT | 16% | 15% | 31% | 0% |  |
| XRPUSDT | 16% | 16% | 31% | 0% |  |
| ETCUSDT | 15% | 18% | 30% | 0% |  |
| DOGEUSDT | 15% | 15% | 29% | 0% |  |
| ETHUSDT | 15% | 15% | 32% | 0% |  |
| AAVEUSDT | 15% | 14% | 33% | 0% |  |
| SOLUSDT | 15% | 15% | 28% | 0% |  |
| FILUSDT | 15% | 16% | 29% | 0% |  |
| BNBUSDT | 15% | 15% | 27% | 0% |  |
| WIFUSDT | 15% | 16% | 27% | 0% |  |
| BCHUSDT | 14% | 13% | 28% | 0% |  |
| TIAUSDT | 13% | 16% | 25% | 0% |  |
| NEARUSDT | 13% | 15% | 28% | 0% |  |
| OPUSDT | 12% | 15% | 26% | 0% |  |
| INJUSDT | 12% | 14% | 26% | 0% |  |
