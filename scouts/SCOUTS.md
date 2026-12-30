# UpScout / DownScout (hourly candles, 24-hour horizon) — forward record

Updated 2026-12-30 20:01 UTC. Predictions so far: 8329; scored (horizon passed): 7608. Current models trained to 2026-12-01; historical rows may use earlier models. Every prediction is written before its outcome is known. Information only: no bot trades these.

| Scout | forward AUC | flagged calls | hit rate when flagged | base rate | paper P&L of flags after costs |
|---|---|---|---|---|---|
| UpScout | 0.567 | 61 | 13.1% | 6.9% | -1 bp/trade |
| DownScout | 0.667 | 94 | 9.6% | 16.3% | -136 bp/trade |

Skill is real only if forward AUC stays above 0.55 and flagged hit rates stay above the base rate over hundreds of scored calls (history: UpScout AUC 0.61, DownScout 0.57 in 2025–26).

## What it said, and what came

| Scout | it said | it came | scored |
|---|---|---|---|
| UpScout | up to 10% | 2.7% | 1879 |
| UpScout | 10% to 20% | 8.5% | 4730 |
| UpScout | 20% to 30% | 7.2% | 964 |
| DownScout | up to 10% | 7.8% | 2352 |
| DownScout | 10% to 20% | 18.8% | 4605 |
| DownScout | 20% to 30% | 31.7% | 583 |

## Latest call (2026-12-30T19:00 UTC)

| coin | says up move 24h | says down move 24h | says trend turns up | says trend turns down | flags |
|---|---|---|---|---|---|
| ETCUSDT | 35% | 18% | 0% | 28% | UP |
| DOGEUSDT | 32% | 17% | 39% | 0% | UP |
| LINKUSDT | 31% | 16% | 0% | 23% | UP |
| AVAXUSDT | 25% | 19% | 0% | 27% |  |
| SUIUSDT | 25% | 18% | 30% | 0% |  |
| ADAUSDT | 24% | 18% | 0% | 25% |  |
| 1000PEPEUSDT | 23% | 16% | 0% | 27% |  |
| APTUSDT | 23% | 17% | 30% | 0% |  |
| SEIUSDT | 22% | 17% | 0% | 32% |  |
| ARBUSDT | 22% | 18% | 0% | 28% |  |
| NEARUSDT | 22% | 18% | 0% | 29% |  |
| ATOMUSDT | 21% | 17% | 0% | 27% |  |
| TRXUSDT | 21% | 19% | 0% | 31% |  |
| HBARUSDT | 21% | 21% | 0% | 21% |  |
| XLMUSDT | 20% | 20% | 28% | 0% |  |
| BCHUSDT | 20% | 17% | 0% | 30% |  |
| FILUSDT | 20% | 17% | 0% | 29% |  |
| XRPUSDT | 20% | 16% | 33% | 0% |  |
| LTCUSDT | 20% | 19% | 0% | 32% |  |
| SOLUSDT | 19% | 17% | 31% | 0% |  |
| DOTUSDT | 19% | 18% | 0% | 27% |  |
| BNBUSDT | 19% | 18% | 0% | 25% |  |
| AAVEUSDT | 18% | 16% | 0% | 29% |  |
| OPUSDT | 18% | 17% | 0% | 29% |  |
| INJUSDT | 17% | 15% | 37% | 0% |  |
| TIAUSDT | 17% | 16% | 0% | 26% |  |
| UNIUSDT | 15% | 16% | 0% | 30% |  |
| BTCUSDT | 14% | 17% | 0% | 30% |  |
| WIFUSDT | 14% | 16% | 26% | 0% |  |
| ETHUSDT | 14% | 16% | 0% | 29% |  |
