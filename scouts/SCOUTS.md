# UpScout / DownScout (hourly candles, 24-hour horizon) — forward record

Updated 2026-12-30 09:01 UTC. Predictions so far: 7999; scored (horizon passed): 7278. Current models trained to 2026-12-01; historical rows may use earlier models. Every prediction is written before its outcome is known. Information only: no bot trades these.

| Scout | forward AUC | flagged calls | hit rate when flagged | base rate | paper P&L of flags after costs |
|---|---|---|---|---|---|
| UpScout | 0.566 | 60 | 13.3% | 6.6% | -3 bp/trade |
| DownScout | 0.672 | 94 | 9.6% | 17.0% | -136 bp/trade |

Skill is real only if forward AUC stays above 0.55 and flagged hit rates stay above the base rate over hundreds of scored calls (history: UpScout AUC 0.61, DownScout 0.57 in 2025–26).

## What it said, and what came

| Scout | it said | it came | scored |
|---|---|---|---|
| UpScout | up to 10% | 2.7% | 1879 |
| UpScout | 10% to 20% | 8.1% | 4460 |
| UpScout | 20% to 30% | 7.3% | 904 |
| DownScout | up to 10% | 7.8% | 2352 |
| DownScout | 10% to 20% | 20.3% | 4276 |
| DownScout | 20% to 30% | 31.8% | 582 |

## Latest call (2026-12-30T08:00 UTC)

| coin | says up move 24h | says down move 24h | says trend turns up | says trend turns down | flags |
|---|---|---|---|---|---|
| DOGEUSDT | 36% | 16% | 0% | 25% | UP |
| ETCUSDT | 30% | 18% | 0% | 25% | UP |
| LTCUSDT | 29% | 18% | 21% | 0% | UP |
| APTUSDT | 28% | 17% | 0% | 25% |  |
| LINKUSDT | 27% | 17% | 0% | 25% |  |
| ARBUSDT | 27% | 17% | 0% | 29% |  |
| ADAUSDT | 25% | 15% | 0% | 23% |  |
| TIAUSDT | 24% | 17% | 0% | 27% |  |
| AVAXUSDT | 23% | 17% | 0% | 24% |  |
| SUIUSDT | 23% | 16% | 0% | 24% |  |
| NEARUSDT | 23% | 19% | 0% | 27% |  |
| SEIUSDT | 23% | 16% | 0% | 24% |  |
| ATOMUSDT | 23% | 17% | 0% | 25% |  |
| TRXUSDT | 23% | 18% | 33% | 0% |  |
| DOTUSDT | 23% | 17% | 0% | 25% |  |
| 1000PEPEUSDT | 23% | 17% | 0% | 27% |  |
| INJUSDT | 22% | 17% | 0% | 27% |  |
| FILUSDT | 22% | 15% | 0% | 27% |  |
| SOLUSDT | 22% | 19% | 0% | 29% |  |
| WIFUSDT | 22% | 18% | 0% | 28% |  |
| XRPUSDT | 21% | 15% | 0% | 24% |  |
| AAVEUSDT | 21% | 16% | 29% | 0% |  |
| ETHUSDT | 19% | 18% | 0% | 27% |  |
| BCHUSDT | 18% | 18% | 0% | 27% |  |
| XLMUSDT | 18% | 19% | 0% | 27% |  |
| OPUSDT | 18% | 17% | 0% | 27% |  |
| UNIUSDT | 18% | 18% | 0% | 26% |  |
| BNBUSDT | 18% | 17% | 0% | 27% |  |
| HBARUSDT | 17% | 17% | 26% | 0% |  |
| BTCUSDT | 15% | 17% | 0% | 29% |  |
