# UpScout / DownScout (hourly candles, 24-hour horizon) — forward record

Updated 2026-12-30 17:01 UTC. Predictions so far: 8239; scored (horizon passed): 7518. Current models trained to 2026-12-01; historical rows may use earlier models. Every prediction is written before its outcome is known. Information only: no bot trades these.

| Scout | forward AUC | flagged calls | hit rate when flagged | base rate | paper P&L of flags after costs |
|---|---|---|---|---|---|
| UpScout | 0.566 | 61 | 13.1% | 6.9% | -1 bp/trade |
| DownScout | 0.668 | 94 | 9.6% | 16.5% | -136 bp/trade |

Skill is real only if forward AUC stays above 0.55 and flagged hit rates stay above the base rate over hundreds of scored calls (history: UpScout AUC 0.61, DownScout 0.57 in 2025–26).

## What it said, and what came

| Scout | it said | it came | scored |
|---|---|---|---|
| UpScout | up to 10% | 2.7% | 1879 |
| UpScout | 10% to 20% | 8.5% | 4651 |
| UpScout | 20% to 30% | 7.1% | 953 |
| DownScout | up to 10% | 7.8% | 2352 |
| DownScout | 10% to 20% | 19.2% | 4515 |
| DownScout | 20% to 30% | 31.7% | 583 |

## Latest call (2026-12-30T16:00 UTC)

| coin | says up move 24h | says down move 24h | says trend turns up | says trend turns down | flags |
|---|---|---|---|---|---|
| DOGEUSDT | 33% | 18% | 0% | 30% | UP |
| ETCUSDT | 30% | 18% | 0% | 28% | UP |
| LINKUSDT | 29% | 18% | 0% | 30% | UP |
| APTUSDT | 28% | 18% | 0% | 31% |  |
| ADAUSDT | 24% | 17% | 0% | 28% |  |
| SUIUSDT | 24% | 18% | 0% | 31% |  |
| ARBUSDT | 24% | 17% | 0% | 31% |  |
| XLMUSDT | 23% | 19% | 0% | 35% |  |
| ATOMUSDT | 23% | 17% | 0% | 28% |  |
| LTCUSDT | 22% | 19% | 0% | 32% |  |
| AVAXUSDT | 22% | 17% | 0% | 27% |  |
| SEIUSDT | 22% | 16% | 0% | 27% |  |
| TRXUSDT | 21% | 18% | 0% | 27% |  |
| 1000PEPEUSDT | 20% | 17% | 0% | 29% |  |
| HBARUSDT | 19% | 19% | 0% | 31% |  |
| XRPUSDT | 19% | 16% | 0% | 32% |  |
| AAVEUSDT | 19% | 17% | 0% | 27% |  |
| DOTUSDT | 19% | 16% | 0% | 26% |  |
| UNIUSDT | 18% | 16% | 0% | 29% |  |
| BCHUSDT | 18% | 16% | 0% | 28% |  |
| INJUSDT | 17% | 16% | 0% | 28% |  |
| NEARUSDT | 17% | 16% | 0% | 27% |  |
| FILUSDT | 17% | 17% | 0% | 31% |  |
| OPUSDT | 17% | 16% | 0% | 27% |  |
| SOLUSDT | 17% | 18% | 0% | 32% |  |
| WIFUSDT | 16% | 16% | 0% | 26% |  |
| BNBUSDT | 15% | 17% | 0% | 27% |  |
| TIAUSDT | 15% | 16% | 0% | 30% |  |
| ETHUSDT | 14% | 17% | 0% | 30% |  |
| BTCUSDT | 13% | 17% | 0% | 30% |  |
