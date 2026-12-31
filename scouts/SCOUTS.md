# UpScout / DownScout (hourly candles, 24-hour horizon) — forward record

Updated 2026-12-31 07:01 UTC. Predictions so far: 8659; scored (horizon passed): 7938. Current models trained to 2026-12-01; historical rows may use earlier models. Every prediction is written before its outcome is known. Information only: no bot trades these.

| Scout | forward AUC | flagged calls | hit rate when flagged | base rate | paper P&L of flags after costs |
|---|---|---|---|---|---|
| UpScout | 0.613 | 66 | 19.7% | 9.2% | +27 bp/trade |
| DownScout | 0.655 | 94 | 9.6% | 15.6% | -136 bp/trade |

Skill is real only if forward AUC stays above 0.55 and flagged hit rates stay above the base rate over hundreds of scored calls (history: UpScout AUC 0.61, DownScout 0.57 in 2025–26).

## What it said, and what came

| Scout | it said | it came | scored |
|---|---|---|---|
| UpScout | up to 10% | 2.7% | 1879 |
| UpScout | 10% to 20% | 10.9% | 4952 |
| UpScout | 20% to 30% | 12.7% | 1070 |
| DownScout | up to 10% | 7.8% | 2352 |
| DownScout | 10% to 20% | 17.7% | 4901 |
| DownScout | 20% to 30% | 30.0% | 617 |

## Latest call (2026-12-31T06:00 UTC)

| coin | says up move 24h | says down move 24h | says trend turns up | says trend turns down | flags |
|---|---|---|---|---|---|
| ATOMUSDT | 36% | 20% | 0% | 28% | UP |
| SEIUSDT | 28% | 16% | 0% | 28% |  |
| LTCUSDT | 27% | 13% | 0% | 24% |  |
| ADAUSDT | 24% | 14% | 0% | 26% |  |
| DOGEUSDT | 24% | 12% | 0% | 24% |  |
| ARBUSDT | 22% | 13% | 0% | 24% |  |
| NEARUSDT | 22% | 13% | 0% | 24% |  |
| BNBUSDT | 22% | 15% | 0% | 28% |  |
| LINKUSDT | 22% | 12% | 0% | 26% |  |
| INJUSDT | 21% | 14% | 0% | 25% |  |
| APTUSDT | 21% | 12% | 0% | 24% |  |
| BCHUSDT | 21% | 15% | 0% | 29% |  |
| XLMUSDT | 21% | 16% | 0% | 31% |  |
| ETCUSDT | 21% | 12% | 0% | 25% |  |
| XRPUSDT | 21% | 13% | 0% | 26% |  |
| TRXUSDT | 20% | 15% | 0% | 26% |  |
| 1000PEPEUSDT | 20% | 15% | 0% | 28% |  |
| SUIUSDT | 20% | 13% | 0% | 27% |  |
| SOLUSDT | 19% | 15% | 0% | 27% |  |
| BTCUSDT | 18% | 15% | 0% | 26% |  |
| HBARUSDT | 18% | 13% | 0% | 26% |  |
| DOTUSDT | 18% | 12% | 0% | 23% |  |
| ETHUSDT | 18% | 15% | 0% | 24% |  |
| FILUSDT | 18% | 14% | 0% | 26% |  |
| OPUSDT | 18% | 14% | 0% | 26% |  |
| AVAXUSDT | 18% | 14% | 0% | 26% |  |
| AAVEUSDT | 17% | 12% | 0% | 23% |  |
| UNIUSDT | 17% | 12% | 0% | 21% |  |
| WIFUSDT | 16% | 15% | 0% | 29% |  |
| TIAUSDT | 16% | 14% | 0% | 26% |  |
