# UpScout / DownScout (hourly candles, 24-hour horizon) — forward record

Updated 2026-12-29 16:01 UTC. Predictions so far: 7489; scored (horizon passed): 6768. Current models trained to 2026-12-01; historical rows may use earlier models. Every prediction is written before its outcome is known. Information only: no bot trades these.

| Scout | forward AUC | flagged calls | hit rate when flagged | base rate | paper P&L of flags after costs |
|---|---|---|---|---|---|
| UpScout | 0.577 | 53 | 15.1% | 6.4% | +3 bp/trade |
| DownScout | 0.674 | 94 | 9.6% | 17.7% | -136 bp/trade |

Skill is real only if forward AUC stays above 0.55 and flagged hit rates stay above the base rate over hundreds of scored calls (history: UpScout AUC 0.61, DownScout 0.57 in 2025–26).

## What it said, and what came

| Scout | it said | it came | scored |
|---|---|---|---|
| UpScout | up to 10% | 2.7% | 1879 |
| UpScout | 10% to 20% | 7.9% | 4069 |
| UpScout | 20% to 30% | 7.6% | 787 |
| DownScout | up to 10% | 7.8% | 2347 |
| DownScout | 10% to 20% | 22.0% | 3773 |
| DownScout | 20% to 30% | 31.7% | 580 |

## Latest call (2026-12-29T15:00 UTC)

| coin | says up move 24h | says down move 24h | says trend turns up | says trend turns down | flags |
|---|---|---|---|---|---|
| TRXUSDT | 24% | 19% | 0% | 24% |  |
| ETCUSDT | 23% | 16% | 32% | 0% |  |
| LTCUSDT | 22% | 15% | 0% | 29% |  |
| XLMUSDT | 21% | 16% | 29% | 0% |  |
| FILUSDT | 20% | 15% | 0% | 22% |  |
| SEIUSDT | 20% | 15% | 0% | 25% |  |
| DOGEUSDT | 20% | 14% | 28% | 0% |  |
| APTUSDT | 18% | 16% | 25% | 0% |  |
| TIAUSDT | 18% | 14% | 0% | 27% |  |
| OPUSDT | 18% | 15% | 0% | 25% |  |
| ATOMUSDT | 18% | 14% | 0% | 26% |  |
| AVAXUSDT | 18% | 17% | 30% | 0% |  |
| SUIUSDT | 17% | 15% | 28% | 0% |  |
| UNIUSDT | 17% | 17% | 24% | 0% |  |
| 1000PEPEUSDT | 17% | 19% | 0% | 32% |  |
| XRPUSDT | 17% | 15% | 26% | 0% |  |
| WIFUSDT | 17% | 14% | 0% | 27% |  |
| LINKUSDT | 17% | 14% | 33% | 0% |  |
| ADAUSDT | 17% | 15% | 30% | 0% |  |
| SOLUSDT | 17% | 18% | 24% | 0% |  |
| AAVEUSDT | 17% | 15% | 23% | 0% |  |
| ARBUSDT | 16% | 14% | 29% | 0% |  |
| NEARUSDT | 15% | 14% | 0% | 25% |  |
| ETHUSDT | 15% | 16% | 25% | 0% |  |
| DOTUSDT | 15% | 14% | 25% | 0% |  |
| HBARUSDT | 14% | 15% | 28% | 0% |  |
| BTCUSDT | 14% | 17% | 22% | 0% |  |
| BNBUSDT | 13% | 17% | 26% | 0% |  |
| BCHUSDT | 13% | 14% | 25% | 0% |  |
| INJUSDT | 13% | 15% | 27% | 0% |  |
