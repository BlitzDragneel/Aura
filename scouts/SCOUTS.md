# UpScout / DownScout (hourly candles, 24-hour horizon) — forward record

Updated 2026-12-30 23:01 UTC. Predictions so far: 8419; scored (horizon passed): 7698. Current models trained to 2026-12-01; historical rows may use earlier models. Every prediction is written before its outcome is known. Information only: no bot trades these.

| Scout | forward AUC | flagged calls | hit rate when flagged | base rate | paper P&L of flags after costs |
|---|---|---|---|---|---|
| UpScout | 0.565 | 61 | 13.1% | 7.0% | -1 bp/trade |
| DownScout | 0.666 | 94 | 9.6% | 16.1% | -136 bp/trade |

Skill is real only if forward AUC stays above 0.55 and flagged hit rates stay above the base rate over hundreds of scored calls (history: UpScout AUC 0.61, DownScout 0.57 in 2025–26).

## What it said, and what came

| Scout | it said | it came | scored |
|---|---|---|---|
| UpScout | up to 10% | 2.7% | 1879 |
| UpScout | 10% to 20% | 8.6% | 4799 |
| UpScout | 20% to 30% | 7.1% | 985 |
| DownScout | up to 10% | 7.8% | 2352 |
| DownScout | 10% to 20% | 18.5% | 4691 |
| DownScout | 20% to 30% | 31.5% | 587 |

## Latest call (2026-12-30T22:00 UTC)

| coin | says up move 24h | says down move 24h | says trend turns up | says trend turns down | flags |
|---|---|---|---|---|---|
| DOGEUSDT | 29% | 19% | 34% | 0% | UP |
| ETCUSDT | 29% | 19% | 30% | 0% | UP |
| SUIUSDT | 25% | 19% | 36% | 0% |  |
| APTUSDT | 24% | 18% | 33% | 0% |  |
| LTCUSDT | 24% | 20% | 31% | 0% |  |
| XLMUSDT | 24% | 20% | 34% | 0% |  |
| LINKUSDT | 23% | 17% | 34% | 0% |  |
| ARBUSDT | 23% | 19% | 30% | 0% |  |
| XRPUSDT | 23% | 19% | 33% | 0% |  |
| AVAXUSDT | 21% | 19% | 26% | 0% |  |
| NEARUSDT | 21% | 18% | 0% | 29% |  |
| TRXUSDT | 21% | 19% | 0% | 36% |  |
| SEIUSDT | 20% | 17% | 26% | 0% |  |
| ADAUSDT | 20% | 18% | 25% | 0% |  |
| HBARUSDT | 20% | 19% | 33% | 0% |  |
| OPUSDT | 19% | 19% | 0% | 29% |  |
| ATOMUSDT | 19% | 17% | 24% | 0% |  |
| UNIUSDT | 19% | 19% | 0% | 29% |  |
| BCHUSDT | 18% | 18% | 25% | 0% |  |
| BNBUSDT | 18% | 19% | 26% | 0% |  |
| SOLUSDT | 18% | 19% | 30% | 0% |  |
| DOTUSDT | 18% | 17% | 28% | 0% |  |
| AAVEUSDT | 18% | 17% | 0% | 30% |  |
| 1000PEPEUSDT | 17% | 19% | 0% | 32% |  |
| INJUSDT | 17% | 17% | 26% | 0% |  |
| TIAUSDT | 17% | 18% | 21% | 0% |  |
| BTCUSDT | 17% | 21% | 27% | 0% |  |
| FILUSDT | 16% | 21% | 23% | 0% |  |
| WIFUSDT | 15% | 20% | 22% | 0% |  |
| ETHUSDT | 14% | 20% | 23% | 0% |  |
