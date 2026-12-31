# UpScout / DownScout (hourly candles, 24-hour horizon) — forward record

Updated 2026-12-31 05:01 UTC. Predictions so far: 8599; scored (horizon passed): 7878. Current models trained to 2026-12-01; historical rows may use earlier models. Every prediction is written before its outcome is known. Information only: no bot trades these.

| Scout | forward AUC | flagged calls | hit rate when flagged | base rate | paper P&L of flags after costs |
|---|---|---|---|---|---|
| UpScout | 0.597 | 63 | 15.9% | 8.7% | +11 bp/trade |
| DownScout | 0.658 | 94 | 9.6% | 15.7% | -136 bp/trade |

Skill is real only if forward AUC stays above 0.55 and flagged hit rates stay above the base rate over hundreds of scored calls (history: UpScout AUC 0.61, DownScout 0.57 in 2025–26).

## What it said, and what came

| Scout | it said | it came | scored |
|---|---|---|---|
| UpScout | up to 10% | 2.7% | 1879 |
| UpScout | 10% to 20% | 10.6% | 4931 |
| UpScout | 20% to 30% | 10.5% | 1032 |
| DownScout | up to 10% | 7.8% | 2352 |
| DownScout | 10% to 20% | 17.9% | 4846 |
| DownScout | 20% to 30% | 30.2% | 612 |

## Latest call (2026-12-31T04:00 UTC)

| coin | says up move 24h | says down move 24h | says trend turns up | says trend turns down | flags |
|---|---|---|---|---|---|
| ATOMUSDT | 36% | 16% | 0% | 20% | UP |
| SUIUSDT | 31% | 16% | 0% | 20% | UP |
| DOGEUSDT | 30% | 14% | 0% | 17% | UP |
| ADAUSDT | 30% | 13% | 0% | 19% | UP |
| BNBUSDT | 29% | 17% | 0% | 22% | UP |
| LTCUSDT | 29% | 13% | 0% | 17% | UP |
| LINKUSDT | 28% | 12% | 0% | 18% |  |
| 1000PEPEUSDT | 28% | 13% | 0% | 20% |  |
| ETCUSDT | 27% | 13% | 0% | 16% |  |
| AVAXUSDT | 27% | 13% | 0% | 18% |  |
| XLMUSDT | 26% | 14% | 0% | 21% |  |
| OPUSDT | 25% | 12% | 0% | 22% |  |
| NEARUSDT | 25% | 13% | 0% | 19% |  |
| SEIUSDT | 24% | 12% | 0% | 17% |  |
| APTUSDT | 24% | 11% | 0% | 18% |  |
| TRXUSDT | 24% | 16% | 0% | 23% |  |
| BCHUSDT | 24% | 14% | 0% | 20% |  |
| ARBUSDT | 24% | 11% | 0% | 19% |  |
| DOTUSDT | 23% | 10% | 0% | 17% |  |
| FILUSDT | 23% | 14% | 0% | 21% |  |
| SOLUSDT | 22% | 14% | 0% | 19% |  |
| XRPUSDT | 22% | 12% | 0% | 19% |  |
| BTCUSDT | 22% | 16% | 0% | 20% |  |
| HBARUSDT | 21% | 12% | 0% | 19% |  |
| AAVEUSDT | 20% | 11% | 0% | 19% |  |
| ETHUSDT | 19% | 16% | 0% | 22% |  |
| INJUSDT | 18% | 11% | 0% | 18% |  |
| UNIUSDT | 18% | 12% | 0% | 18% |  |
| WIFUSDT | 18% | 14% | 0% | 23% |  |
| TIAUSDT | 17% | 14% | 0% | 22% |  |
