# UpScout / DownScout (hourly candles, 24-hour horizon) — forward record

Updated 2026-12-30 07:01 UTC. Predictions so far: 7939; scored (horizon passed): 7218. Current models trained to 2026-12-01; historical rows may use earlier models. Every prediction is written before its outcome is known. Information only: no bot trades these.

| Scout | forward AUC | flagged calls | hit rate when flagged | base rate | paper P&L of flags after costs |
|---|---|---|---|---|---|
| UpScout | 0.567 | 58 | 13.8% | 6.6% | -3 bp/trade |
| DownScout | 0.673 | 94 | 9.6% | 17.1% | -136 bp/trade |

Skill is real only if forward AUC stays above 0.55 and flagged hit rates stay above the base rate over hundreds of scored calls (history: UpScout AUC 0.61, DownScout 0.57 in 2025–26).

## What it said, and what came

| Scout | it said | it came | scored |
|---|---|---|---|
| UpScout | up to 10% | 2.7% | 1879 |
| UpScout | 10% to 20% | 8.0% | 4416 |
| UpScout | 20% to 30% | 7.4% | 889 |
| DownScout | up to 10% | 7.8% | 2352 |
| DownScout | 10% to 20% | 20.5% | 4216 |
| DownScout | 20% to 30% | 31.8% | 582 |

## Latest call (2026-12-30T06:00 UTC)

| coin | says up move 24h | says down move 24h | says trend turns up | says trend turns down | flags |
|---|---|---|---|---|---|
| DOGEUSDT | 31% | 17% | 0% | 28% | UP |
| ETCUSDT | 30% | 18% | 30% | 0% | UP |
| LTCUSDT | 28% | 19% | 32% | 0% |  |
| LINKUSDT | 28% | 18% | 34% | 0% |  |
| ARBUSDT | 26% | 16% | 28% | 0% |  |
| TIAUSDT | 25% | 19% | 0% | 30% |  |
| APTUSDT | 25% | 18% | 0% | 28% |  |
| 1000PEPEUSDT | 24% | 17% | 0% | 29% |  |
| AVAXUSDT | 23% | 18% | 31% | 0% |  |
| FILUSDT | 23% | 17% | 23% | 0% |  |
| SEIUSDT | 23% | 17% | 31% | 0% |  |
| SUIUSDT | 23% | 18% | 0% | 28% |  |
| ADAUSDT | 22% | 17% | 0% | 27% |  |
| INJUSDT | 21% | 17% | 0% | 27% |  |
| TRXUSDT | 21% | 17% | 37% | 0% |  |
| WIFUSDT | 21% | 18% | 0% | 27% |  |
| ATOMUSDT | 21% | 17% | 27% | 0% |  |
| DOTUSDT | 21% | 17% | 0% | 27% |  |
| NEARUSDT | 20% | 20% | 0% | 30% |  |
| ETHUSDT | 20% | 19% | 0% | 30% |  |
| SOLUSDT | 20% | 19% | 0% | 31% |  |
| XLMUSDT | 20% | 19% | 0% | 27% |  |
| XRPUSDT | 20% | 16% | 0% | 28% |  |
| UNIUSDT | 20% | 19% | 23% | 0% |  |
| HBARUSDT | 20% | 17% | 31% | 0% |  |
| OPUSDT | 19% | 16% | 24% | 0% |  |
| AAVEUSDT | 18% | 16% | 28% | 0% |  |
| BCHUSDT | 18% | 18% | 26% | 0% |  |
| BNBUSDT | 16% | 18% | 28% | 0% |  |
| BTCUSDT | 14% | 19% | 0% | 36% |  |
