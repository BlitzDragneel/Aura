# UpScout / DownScout (hourly candles, 24-hour horizon) — forward record

Updated 2026-12-31 20:01 UTC. Predictions so far: 9049; scored (horizon passed): 8328. Current models trained to 2026-12-01; historical rows may use earlier models. Every prediction is written before its outcome is known. Information only: no bot trades these.

| Scout | forward AUC | flagged calls | hit rate when flagged | base rate | paper P&L of flags after costs |
|---|---|---|---|---|---|
| UpScout | 0.629 | 96 | 27.1% | 10.1% | +64 bp/trade |
| DownScout | 0.642 | 94 | 9.6% | 15.0% | -136 bp/trade |

Skill is real only if forward AUC stays above 0.55 and flagged hit rates stay above the base rate over hundreds of scored calls (history: UpScout AUC 0.61, DownScout 0.57 in 2025–26).

## What it said, and what came

| Scout | it said | it came | scored |
|---|---|---|---|
| UpScout | up to 10% | 2.7% | 1879 |
| UpScout | 10% to 20% | 11.4% | 5114 |
| UpScout | 20% to 30% | 14.9% | 1277 |
| DownScout | up to 10% | 7.8% | 2352 |
| DownScout | 10% to 20% | 16.5% | 5283 |
| DownScout | 20% to 30% | 29.8% | 625 |

## Latest call (2026-12-31T19:00 UTC)

| coin | says up move 24h | says down move 24h | says trend turns up | says trend turns down | flags |
|---|---|---|---|---|---|
| TRXUSDT | 25% | 17% | 0% | 28% |  |
| ATOMUSDT | 19% | 18% | 25% | 0% |  |
| XLMUSDT | 17% | 20% | 29% | 0% |  |
| HBARUSDT | 16% | 20% | 25% | 0% |  |
| FILUSDT | 16% | 17% | 25% | 0% |  |
| XRPUSDT | 16% | 18% | 30% | 0% |  |
| BNBUSDT | 15% | 17% | 27% | 0% |  |
| ETHUSDT | 15% | 17% | 26% | 0% |  |
| DOGEUSDT | 14% | 17% | 25% | 0% |  |
| SOLUSDT | 14% | 16% | 27% | 0% |  |
| BTCUSDT | 14% | 16% | 27% | 0% |  |
| LINKUSDT | 14% | 19% | 24% | 0% |  |
| ETCUSDT | 14% | 19% | 28% | 0% |  |
| LTCUSDT | 13% | 16% | 29% | 0% |  |
| ADAUSDT | 13% | 19% | 30% | 0% |  |
| SUIUSDT | 13% | 18% | 24% | 0% |  |
| AVAXUSDT | 13% | 19% | 23% | 0% |  |
| BCHUSDT | 13% | 16% | 26% | 0% |  |
| APTUSDT | 12% | 17% | 20% | 0% |  |
| DOTUSDT | 12% | 17% | 22% | 0% |  |
| AAVEUSDT | 12% | 15% | 22% | 0% |  |
| WIFUSDT | 12% | 15% | 20% | 0% |  |
| SEIUSDT | 12% | 17% | 26% | 0% |  |
| NEARUSDT | 12% | 13% | 23% | 0% |  |
| UNIUSDT | 12% | 16% | 20% | 0% |  |
| ARBUSDT | 12% | 19% | 21% | 0% |  |
| TIAUSDT | 11% | 16% | 20% | 0% |  |
| 1000PEPEUSDT | 11% | 17% | 19% | 0% |  |
| INJUSDT | 10% | 15% | 22% | 0% |  |
| OPUSDT | 9% | 16% | 19% | 0% |  |
