# UpScout / DownScout (hourly candles, 24-hour horizon) — forward record

Updated 2026-12-30 06:29 UTC. Predictions so far: 7909; scored (horizon passed): 7188. Current models trained to 2026-12-01; historical rows may use earlier models. Every prediction is written before its outcome is known. Information only: no bot trades these.

| Scout | forward AUC | flagged calls | hit rate when flagged | base rate | paper P&L of flags after costs |
|---|---|---|---|---|---|
| UpScout | 0.568 | 57 | 14.0% | 6.6% | -3 bp/trade |
| DownScout | 0.673 | 94 | 9.6% | 17.2% | -136 bp/trade |

Skill is real only if forward AUC stays above 0.55 and flagged hit rates stay above the base rate over hundreds of scored calls (history: UpScout AUC 0.61, DownScout 0.57 in 2025–26).

## What it said, and what came

| Scout | it said | it came | scored |
|---|---|---|---|
| UpScout | up to 10% | 2.7% | 1879 |
| UpScout | 10% to 20% | 8.0% | 4389 |
| UpScout | 20% to 30% | 7.4% | 886 |
| DownScout | up to 10% | 7.8% | 2352 |
| DownScout | 10% to 20% | 20.6% | 4186 |
| DownScout | 20% to 30% | 31.8% | 582 |

## Latest call (2026-12-30T05:00 UTC)

| coin | says up move 24h | says down move 24h | says trend turns up | says trend turns down | flags |
|---|---|---|---|---|---|
| ETCUSDT | 30% | 19% | 26% | 0% | UP |
| LTCUSDT | 28% | 20% | 31% | 0% |  |
| DOGEUSDT | 28% | 18% | 31% | 0% |  |
| TIAUSDT | 28% | 22% | 0% | 30% |  |
| LINKUSDT | 27% | 19% | 33% | 0% |  |
| ARBUSDT | 26% | 17% | 27% | 0% |  |
| APTUSDT | 25% | 18% | 23% | 0% |  |
| ADAUSDT | 24% | 18% | 0% | 29% |  |
| INJUSDT | 24% | 19% | 0% | 28% |  |
| WIFUSDT | 23% | 22% | 0% | 29% |  |
| SEIUSDT | 23% | 18% | 33% | 0% |  |
| SUIUSDT | 23% | 18% | 28% | 0% |  |
| ETHUSDT | 23% | 19% | 0% | 30% |  |
| AVAXUSDT | 22% | 19% | 28% | 0% |  |
| FILUSDT | 22% | 17% | 22% | 0% |  |
| 1000PEPEUSDT | 22% | 18% | 0% | 30% |  |
| TRXUSDT | 21% | 17% | 37% | 0% |  |
| NEARUSDT | 21% | 20% | 0% | 31% |  |
| DOTUSDT | 20% | 19% | 0% | 28% |  |
| SOLUSDT | 20% | 21% | 24% | 0% |  |
| ATOMUSDT | 20% | 18% | 27% | 0% |  |
| UNIUSDT | 20% | 20% | 27% | 0% |  |
| AAVEUSDT | 20% | 17% | 26% | 0% |  |
| XRPUSDT | 18% | 16% | 21% | 0% |  |
| XLMUSDT | 18% | 21% | 0% | 29% |  |
| BCHUSDT | 18% | 19% | 27% | 0% |  |
| HBARUSDT | 18% | 18% | 27% | 0% |  |
| OPUSDT | 17% | 18% | 27% | 0% |  |
| BNBUSDT | 17% | 19% | 25% | 0% |  |
| BTCUSDT | 14% | 19% | 24% | 0% |  |
