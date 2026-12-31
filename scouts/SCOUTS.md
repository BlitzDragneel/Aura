# UpScout / DownScout (hourly candles, 24-hour horizon) — forward record

Updated 2026-12-31 13:01 UTC. Predictions so far: 8839; scored (horizon passed): 8118. Current models trained to 2026-12-01; historical rows may use earlier models. Every prediction is written before its outcome is known. Information only: no bot trades these.

| Scout | forward AUC | flagged calls | hit rate when flagged | base rate | paper P&L of flags after costs |
|---|---|---|---|---|---|
| UpScout | 0.633 | 82 | 30.5% | 10.0% | +74 bp/trade |
| DownScout | 0.649 | 94 | 9.6% | 15.3% | -136 bp/trade |

Skill is real only if forward AUC stays above 0.55 and flagged hit rates stay above the base rate over hundreds of scored calls (history: UpScout AUC 0.61, DownScout 0.57 in 2025–26).

## What it said, and what came

| Scout | it said | it came | scored |
|---|---|---|---|
| UpScout | up to 10% | 2.7% | 1879 |
| UpScout | 10% to 20% | 11.4% | 5003 |
| UpScout | 20% to 30% | 14.7% | 1187 |
| DownScout | up to 10% | 7.8% | 2352 |
| DownScout | 10% to 20% | 17.1% | 5079 |
| DownScout | 20% to 30% | 29.9% | 619 |

## Latest call (2026-12-31T12:00 UTC)

| coin | says up move 24h | says down move 24h | says trend turns up | says trend turns down | flags |
|---|---|---|---|---|---|
| ATOMUSDT | 32% | 15% | 0% | 26% | UP |
| SOLUSDT | 27% | 19% | 0% | 29% |  |
| LTCUSDT | 26% | 13% | 0% | 24% |  |
| SEIUSDT | 25% | 13% | 0% | 27% |  |
| NEARUSDT | 24% | 15% | 0% | 24% |  |
| ADAUSDT | 24% | 14% | 0% | 25% |  |
| TRXUSDT | 23% | 16% | 37% | 0% |  |
| XLMUSDT | 23% | 17% | 0% | 28% |  |
| SUIUSDT | 23% | 15% | 0% | 26% |  |
| BNBUSDT | 22% | 14% | 0% | 25% |  |
| DOGEUSDT | 22% | 12% | 0% | 24% |  |
| LINKUSDT | 22% | 14% | 0% | 25% |  |
| XRPUSDT | 20% | 14% | 0% | 23% |  |
| ETCUSDT | 20% | 13% | 0% | 26% |  |
| ARBUSDT | 20% | 15% | 0% | 27% |  |
| APTUSDT | 20% | 13% | 0% | 26% |  |
| TIAUSDT | 20% | 13% | 0% | 27% |  |
| BTCUSDT | 20% | 13% | 0% | 25% |  |
| BCHUSDT | 19% | 14% | 0% | 26% |  |
| 1000PEPEUSDT | 19% | 15% | 25% | 0% |  |
| ETHUSDT | 19% | 13% | 0% | 23% |  |
| AVAXUSDT | 18% | 13% | 0% | 27% |  |
| HBARUSDT | 17% | 13% | 0% | 24% |  |
| AAVEUSDT | 16% | 13% | 0% | 25% |  |
| INJUSDT | 16% | 12% | 0% | 26% |  |
| FILUSDT | 16% | 12% | 0% | 26% |  |
| OPUSDT | 15% | 13% | 0% | 25% |  |
| WIFUSDT | 15% | 14% | 0% | 28% |  |
| UNIUSDT | 14% | 12% | 0% | 23% |  |
| DOTUSDT | 13% | 13% | 0% | 26% |  |
