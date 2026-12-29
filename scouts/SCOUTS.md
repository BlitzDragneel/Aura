# UpScout / DownScout (hourly candles, 24-hour horizon) — forward record

Updated 2026-12-29 14:01 UTC. Predictions so far: 7429; scored (horizon passed): 6708. Current models trained to 2026-12-01; historical rows may use earlier models. Every prediction is written before its outcome is known. Information only: no bot trades these.

| Scout | forward AUC | flagged calls | hit rate when flagged | base rate | paper P&L of flags after costs |
|---|---|---|---|---|---|
| UpScout | 0.577 | 53 | 15.1% | 6.4% | +3 bp/trade |
| DownScout | 0.676 | 94 | 9.6% | 17.9% | -136 bp/trade |

Skill is real only if forward AUC stays above 0.55 and flagged hit rates stay above the base rate over hundreds of scored calls (history: UpScout AUC 0.61, DownScout 0.57 in 2025–26).

## What it said, and what came

| Scout | it said | it came | scored |
|---|---|---|---|
| UpScout | up to 10% | 2.7% | 1879 |
| UpScout | 10% to 20% | 7.8% | 4013 |
| UpScout | 20% to 30% | 7.4% | 783 |
| DownScout | up to 10% | 7.8% | 2347 |
| DownScout | 10% to 20% | 22.4% | 3713 |
| DownScout | 20% to 30% | 31.7% | 580 |

## Latest call (2026-12-29T13:00 UTC)

| coin | says up move 24h | says down move 24h | says trend turns up | says trend turns down | flags |
|---|---|---|---|---|---|
| TRXUSDT | 26% | 18% | 0% | 25% |  |
| LTCUSDT | 25% | 14% | 0% | 18% |  |
| ETCUSDT | 24% | 16% | 32% | 0% |  |
| XLMUSDT | 23% | 15% | 31% | 0% |  |
| DOGEUSDT | 20% | 14% | 29% | 0% |  |
| SEIUSDT | 20% | 14% | 0% | 22% |  |
| DOTUSDT | 19% | 14% | 28% | 0% |  |
| APTUSDT | 19% | 15% | 0% | 22% |  |
| FILUSDT | 19% | 14% | 0% | 23% |  |
| XRPUSDT | 18% | 14% | 28% | 0% |  |
| ARBUSDT | 18% | 13% | 31% | 0% |  |
| LINKUSDT | 18% | 14% | 0% | 21% |  |
| 1000PEPEUSDT | 18% | 18% | 0% | 24% |  |
| ATOMUSDT | 18% | 14% | 0% | 22% |  |
| UNIUSDT | 18% | 17% | 0% | 25% |  |
| OPUSDT | 18% | 15% | 0% | 24% |  |
| TIAUSDT | 17% | 14% | 0% | 24% |  |
| SUIUSDT | 16% | 15% | 0% | 22% |  |
| ADAUSDT | 16% | 15% | 0% | 19% |  |
| AAVEUSDT | 16% | 14% | 0% | 22% |  |
| SOLUSDT | 16% | 17% | 0% | 20% |  |
| WIFUSDT | 16% | 14% | 0% | 21% |  |
| AVAXUSDT | 16% | 15% | 31% | 0% |  |
| ETHUSDT | 15% | 15% | 25% | 0% |  |
| HBARUSDT | 15% | 14% | 0% | 19% |  |
| NEARUSDT | 15% | 13% | 0% | 23% |  |
| BNBUSDT | 14% | 16% | 26% | 0% |  |
| BCHUSDT | 14% | 14% | 25% | 0% |  |
| INJUSDT | 13% | 15% | 0% | 24% |  |
| BTCUSDT | 13% | 16% | 22% | 0% |  |
