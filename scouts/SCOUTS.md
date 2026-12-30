# UpScout / DownScout (hourly candles, 24-hour horizon) — forward record

Updated 2026-12-30 03:03 UTC. Predictions so far: 7819; scored (horizon passed): 7098. Current models trained to 2026-12-01; historical rows may use earlier models. Every prediction is written before its outcome is known. Information only: no bot trades these.

| Scout | forward AUC | flagged calls | hit rate when flagged | base rate | paper P&L of flags after costs |
|---|---|---|---|---|---|
| UpScout | 0.571 | 53 | 15.1% | 6.6% | +3 bp/trade |
| DownScout | 0.674 | 94 | 9.6% | 17.1% | -136 bp/trade |

Skill is real only if forward AUC stays above 0.55 and flagged hit rates stay above the base rate over hundreds of scored calls (history: UpScout AUC 0.61, DownScout 0.57 in 2025–26).

## What it said, and what came

| Scout | it said | it came | scored |
|---|---|---|---|
| UpScout | up to 10% | 2.7% | 1879 |
| UpScout | 10% to 20% | 8.0% | 4329 |
| UpScout | 20% to 30% | 7.7% | 857 |
| DownScout | up to 10% | 7.8% | 2352 |
| DownScout | 10% to 20% | 20.5% | 4098 |
| DownScout | 20% to 30% | 31.7% | 580 |

## Latest call (2026-12-30T02:00 UTC)

| coin | says up move 24h | says down move 24h | says trend turns up | says trend turns down | flags |
|---|---|---|---|---|---|
| LINKUSDT | 28% | 17% | 36% | 0% |  |
| DOGEUSDT | 28% | 17% | 33% | 0% |  |
| FILUSDT | 25% | 17% | 37% | 0% |  |
| 1000PEPEUSDT | 24% | 16% | 0% | 24% |  |
| ETCUSDT | 24% | 17% | 32% | 0% |  |
| SEIUSDT | 22% | 17% | 31% | 0% |  |
| LTCUSDT | 22% | 18% | 31% | 0% |  |
| TRXUSDT | 22% | 18% | 36% | 0% |  |
| AVAXUSDT | 22% | 17% | 32% | 0% |  |
| SUIUSDT | 22% | 18% | 32% | 0% |  |
| WIFUSDT | 21% | 20% | 0% | 28% |  |
| NEARUSDT | 20% | 21% | 0% | 33% |  |
| SOLUSDT | 19% | 19% | 28% | 0% |  |
| APTUSDT | 19% | 18% | 28% | 0% |  |
| ARBUSDT | 19% | 16% | 27% | 0% |  |
| ADAUSDT | 18% | 17% | 29% | 0% |  |
| INJUSDT | 18% | 15% | 31% | 0% |  |
| ATOMUSDT | 18% | 18% | 28% | 0% |  |
| XRPUSDT | 18% | 15% | 30% | 0% |  |
| UNIUSDT | 18% | 18% | 24% | 0% |  |
| ETHUSDT | 18% | 16% | 29% | 0% |  |
| TIAUSDT | 17% | 16% | 28% | 0% |  |
| XLMUSDT | 17% | 18% | 0% | 26% |  |
| BCHUSDT | 17% | 16% | 29% | 0% |  |
| OPUSDT | 17% | 17% | 30% | 0% |  |
| AAVEUSDT | 17% | 16% | 25% | 0% |  |
| BNBUSDT | 16% | 17% | 31% | 0% |  |
| HBARUSDT | 16% | 16% | 31% | 0% |  |
| DOTUSDT | 15% | 19% | 0% | 28% |  |
| BTCUSDT | 14% | 17% | 26% | 0% |  |
