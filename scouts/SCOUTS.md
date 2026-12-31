# UpScout / DownScout (hourly candles, 24-hour horizon) — forward record

Updated 2026-12-31 06:01 UTC. Predictions so far: 8629; scored (horizon passed): 7908. Current models trained to 2026-12-01; historical rows may use earlier models. Every prediction is written before its outcome is known. Information only: no bot trades these.

| Scout | forward AUC | flagged calls | hit rate when flagged | base rate | paper P&L of flags after costs |
|---|---|---|---|---|---|
| UpScout | 0.605 | 64 | 17.2% | 9.0% | +16 bp/trade |
| DownScout | 0.656 | 94 | 9.6% | 15.7% | -136 bp/trade |

Skill is real only if forward AUC stays above 0.55 and flagged hit rates stay above the base rate over hundreds of scored calls (history: UpScout AUC 0.61, DownScout 0.57 in 2025–26).

## What it said, and what came

| Scout | it said | it came | scored |
|---|---|---|---|
| UpScout | up to 10% | 2.7% | 1879 |
| UpScout | 10% to 20% | 10.7% | 4942 |
| UpScout | 20% to 30% | 11.5% | 1051 |
| DownScout | up to 10% | 7.8% | 2352 |
| DownScout | 10% to 20% | 17.8% | 4871 |
| DownScout | 20% to 30% | 30.0% | 617 |

## Latest call (2026-12-31T05:00 UTC)

| coin | says up move 24h | says down move 24h | says trend turns up | says trend turns down | flags |
|---|---|---|---|---|---|
| ATOMUSDT | 29% | 19% | 0% | 31% | UP |
| BNBUSDT | 27% | 20% | 0% | 29% |  |
| LTCUSDT | 25% | 16% | 0% | 25% |  |
| ADAUSDT | 24% | 16% | 0% | 28% |  |
| NEARUSDT | 24% | 13% | 0% | 26% |  |
| LINKUSDT | 23% | 12% | 0% | 27% |  |
| XLMUSDT | 22% | 15% | 0% | 29% |  |
| DOGEUSDT | 22% | 14% | 0% | 26% |  |
| ARBUSDT | 21% | 11% | 0% | 25% |  |
| SUIUSDT | 21% | 14% | 0% | 29% |  |
| 1000PEPEUSDT | 21% | 16% | 0% | 29% |  |
| AVAXUSDT | 20% | 15% | 0% | 28% |  |
| TRXUSDT | 20% | 19% | 0% | 29% |  |
| BCHUSDT | 20% | 16% | 0% | 31% |  |
| OPUSDT | 19% | 14% | 0% | 28% |  |
| SEIUSDT | 19% | 15% | 0% | 26% |  |
| APTUSDT | 19% | 11% | 0% | 26% |  |
| ETCUSDT | 19% | 12% | 0% | 26% |  |
| ETHUSDT | 19% | 19% | 0% | 27% |  |
| BTCUSDT | 18% | 17% | 0% | 29% |  |
| SOLUSDT | 18% | 17% | 0% | 29% |  |
| INJUSDT | 18% | 15% | 0% | 27% |  |
| AAVEUSDT | 18% | 12% | 0% | 27% |  |
| FILUSDT | 18% | 16% | 0% | 29% |  |
| XRPUSDT | 17% | 13% | 0% | 27% |  |
| HBARUSDT | 17% | 14% | 0% | 28% |  |
| DOTUSDT | 17% | 13% | 0% | 26% |  |
| UNIUSDT | 17% | 12% | 0% | 24% |  |
| WIFUSDT | 16% | 15% | 0% | 31% |  |
| TIAUSDT | 15% | 14% | 0% | 29% |  |
