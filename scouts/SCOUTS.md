# UpScout / DownScout (hourly candles, 24-hour horizon) — forward record

Updated 2026-12-30 04:01 UTC. Predictions so far: 7849; scored (horizon passed): 7128. Current models trained to 2026-12-01; historical rows may use earlier models. Every prediction is written before its outcome is known. Information only: no bot trades these.

| Scout | forward AUC | flagged calls | hit rate when flagged | base rate | paper P&L of flags after costs |
|---|---|---|---|---|---|
| UpScout | 0.570 | 54 | 14.8% | 6.6% | -1 bp/trade |
| DownScout | 0.674 | 94 | 9.6% | 17.2% | -136 bp/trade |

Skill is real only if forward AUC stays above 0.55 and flagged hit rates stay above the base rate over hundreds of scored calls (history: UpScout AUC 0.61, DownScout 0.57 in 2025–26).

## What it said, and what came

| Scout | it said | it came | scored |
|---|---|---|---|
| UpScout | up to 10% | 2.7% | 1879 |
| UpScout | 10% to 20% | 8.0% | 4346 |
| UpScout | 20% to 30% | 7.6% | 870 |
| DownScout | up to 10% | 7.8% | 2352 |
| DownScout | 10% to 20% | 20.6% | 4126 |
| DownScout | 20% to 30% | 31.8% | 582 |

## Latest call (2026-12-30T03:00 UTC)

| coin | says up move 24h | says down move 24h | says trend turns up | says trend turns down | flags |
|---|---|---|---|---|---|
| FILUSDT | 24% | 20% | 37% | 0% |  |
| WIFUSDT | 21% | 22% | 0% | 30% |  |
| LINKUSDT | 20% | 23% | 30% | 0% |  |
| DOGEUSDT | 19% | 20% | 26% | 0% |  |
| TRXUSDT | 19% | 18% | 34% | 0% |  |
| NEARUSDT | 19% | 23% | 0% | 36% |  |
| 1000PEPEUSDT | 19% | 19% | 0% | 29% |  |
| SUIUSDT | 18% | 17% | 29% | 0% |  |
| ETCUSDT | 17% | 20% | 29% | 0% |  |
| UNIUSDT | 17% | 17% | 25% | 0% |  |
| ATOMUSDT | 16% | 19% | 27% | 0% |  |
| SEIUSDT | 16% | 20% | 29% | 0% |  |
| SOLUSDT | 16% | 17% | 26% | 0% |  |
| ETHUSDT | 15% | 16% | 28% | 0% |  |
| LTCUSDT | 15% | 22% | 25% | 0% |  |
| AVAXUSDT | 15% | 19% | 28% | 0% |  |
| BNBUSDT | 14% | 18% | 26% | 0% |  |
| ADAUSDT | 14% | 17% | 27% | 0% |  |
| INJUSDT | 14% | 17% | 24% | 0% |  |
| APTUSDT | 14% | 18% | 26% | 0% |  |
| TIAUSDT | 14% | 17% | 23% | 0% |  |
| BCHUSDT | 13% | 20% | 25% | 0% |  |
| AAVEUSDT | 13% | 20% | 22% | 0% |  |
| HBARUSDT | 13% | 18% | 27% | 0% |  |
| ARBUSDT | 13% | 19% | 24% | 0% |  |
| XLMUSDT | 13% | 23% | 0% | 32% |  |
| XRPUSDT | 13% | 17% | 24% | 0% |  |
| BTCUSDT | 12% | 17% | 27% | 0% |  |
| DOTUSDT | 12% | 22% | 0% | 35% |  |
| OPUSDT | 12% | 19% | 26% | 0% |  |
