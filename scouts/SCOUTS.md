# UpScout / DownScout (hourly candles, 24-hour horizon) — forward record

Updated 2026-12-30 08:01 UTC. Predictions so far: 7969; scored (horizon passed): 7248. Current models trained to 2026-12-01; historical rows may use earlier models. Every prediction is written before its outcome is known. Information only: no bot trades these.

| Scout | forward AUC | flagged calls | hit rate when flagged | base rate | paper P&L of flags after costs |
|---|---|---|---|---|---|
| UpScout | 0.567 | 59 | 13.6% | 6.6% | -3 bp/trade |
| DownScout | 0.673 | 94 | 9.6% | 17.1% | -136 bp/trade |

Skill is real only if forward AUC stays above 0.55 and flagged hit rates stay above the base rate over hundreds of scored calls (history: UpScout AUC 0.61, DownScout 0.57 in 2025–26).

## What it said, and what came

| Scout | it said | it came | scored |
|---|---|---|---|
| UpScout | up to 10% | 2.7% | 1879 |
| UpScout | 10% to 20% | 8.0% | 4438 |
| UpScout | 20% to 30% | 7.4% | 897 |
| DownScout | up to 10% | 7.8% | 2352 |
| DownScout | 10% to 20% | 20.4% | 4246 |
| DownScout | 20% to 30% | 31.8% | 582 |

## Latest call (2026-12-30T07:00 UTC)

| coin | says up move 24h | says down move 24h | says trend turns up | says trend turns down | flags |
|---|---|---|---|---|---|
| DOGEUSDT | 39% | 17% | 0% | 27% | UP |
| ETCUSDT | 31% | 19% | 29% | 0% | UP |
| LINKUSDT | 31% | 18% | 35% | 0% | UP |
| LTCUSDT | 29% | 18% | 32% | 0% | UP |
| APTUSDT | 28% | 17% | 0% | 25% |  |
| ARBUSDT | 27% | 17% | 29% | 0% |  |
| SUIUSDT | 26% | 17% | 0% | 25% |  |
| TIAUSDT | 25% | 19% | 0% | 28% |  |
| ADAUSDT | 25% | 16% | 0% | 24% |  |
| INJUSDT | 25% | 17% | 0% | 27% |  |
| TRXUSDT | 24% | 18% | 35% | 0% |  |
| SEIUSDT | 24% | 17% | 31% | 0% |  |
| AVAXUSDT | 23% | 17% | 32% | 0% |  |
| 1000PEPEUSDT | 23% | 17% | 0% | 28% |  |
| FILUSDT | 23% | 16% | 0% | 27% |  |
| ATOMUSDT | 23% | 16% | 0% | 27% |  |
| WIFUSDT | 23% | 21% | 0% | 30% |  |
| XLMUSDT | 22% | 18% | 0% | 24% |  |
| XRPUSDT | 22% | 15% | 0% | 26% |  |
| HBARUSDT | 22% | 17% | 29% | 0% |  |
| SOLUSDT | 21% | 18% | 0% | 27% |  |
| NEARUSDT | 21% | 20% | 0% | 27% |  |
| BCHUSDT | 20% | 18% | 0% | 27% |  |
| ETHUSDT | 20% | 18% | 0% | 28% |  |
| OPUSDT | 19% | 17% | 25% | 0% |  |
| DOTUSDT | 19% | 16% | 0% | 25% |  |
| AAVEUSDT | 19% | 16% | 26% | 0% |  |
| UNIUSDT | 18% | 18% | 26% | 0% |  |
| BNBUSDT | 18% | 18% | 29% | 0% |  |
| BTCUSDT | 14% | 18% | 0% | 32% |  |
