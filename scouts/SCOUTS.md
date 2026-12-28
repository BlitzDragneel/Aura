# UpScout / DownScout (hourly candles, 24-hour horizon) — forward record

Updated 2026-12-28 23:01 UTC. Predictions so far: 6979; scored (horizon passed): 6258. Current models trained to 2026-12-01; historical rows may use earlier models. Every prediction is written before its outcome is known. Information only: no bot trades these.

| Scout | forward AUC | flagged calls | hit rate when flagged | base rate | paper P&L of flags after costs |
|---|---|---|---|---|---|
| UpScout | 0.589 | 53 | 15.1% | 6.1% | +3 bp/trade |
| DownScout | 0.699 | 94 | 9.6% | 19.0% | -136 bp/trade |

Skill is real only if forward AUC stays above 0.55 and flagged hit rates stay above the base rate over hundreds of scored calls (history: UpScout AUC 0.61, DownScout 0.57 in 2025–26).

## What it said, and what came

| Scout | it said | it came | scored |
|---|---|---|---|
| UpScout | up to 10% | 2.7% | 1879 |
| UpScout | 10% to 20% | 7.6% | 3609 |
| UpScout | 20% to 30% | 7.5% | 737 |
| DownScout | up to 10% | 7.8% | 2347 |
| DownScout | 10% to 20% | 24.8% | 3311 |
| DownScout | 20% to 30% | 34.6% | 532 |

## Latest call (2026-12-28T22:00 UTC)

| coin | says up move 24h | says down move 24h | says trend turns up | says trend turns down | flags |
|---|---|---|---|---|---|
| TRXUSDT | 24% | 14% | 41% | 0% | TURN↑ |
| APTUSDT | 22% | 13% | 29% | 0% |  |
| SEIUSDT | 21% | 15% | 30% | 0% |  |
| DOTUSDT | 20% | 11% | 30% | 0% |  |
| ARBUSDT | 20% | 12% | 28% | 0% |  |
| LTCUSDT | 19% | 13% | 32% | 0% |  |
| XLMUSDT | 19% | 14% | 29% | 0% |  |
| FILUSDT | 19% | 12% | 32% | 0% |  |
| ATOMUSDT | 18% | 13% | 29% | 0% |  |
| LINKUSDT | 18% | 14% | 31% | 0% |  |
| AVAXUSDT | 16% | 14% | 26% | 0% |  |
| HBARUSDT | 16% | 14% | 28% | 0% |  |
| SUIUSDT | 16% | 14% | 29% | 0% |  |
| 1000PEPEUSDT | 16% | 13% | 32% | 0% |  |
| ETHUSDT | 15% | 13% | 0% | 23% |  |
| BNBUSDT | 15% | 15% | 0% | 24% |  |
| OPUSDT | 15% | 12% | 26% | 0% |  |
| ETCUSDT | 15% | 15% | 29% | 0% |  |
| BTCUSDT | 14% | 14% | 0% | 23% |  |
| ADAUSDT | 14% | 13% | 28% | 0% |  |
| XRPUSDT | 14% | 13% | 29% | 0% |  |
| DOGEUSDT | 14% | 15% | 29% | 0% |  |
| SOLUSDT | 14% | 13% | 0% | 25% |  |
| WIFUSDT | 13% | 11% | 29% | 0% |  |
| AAVEUSDT | 13% | 11% | 0% | 21% |  |
| BCHUSDT | 13% | 13% | 0% | 17% |  |
| UNIUSDT | 13% | 11% | 0% | 24% |  |
| TIAUSDT | 12% | 12% | 27% | 0% |  |
| INJUSDT | 12% | 12% | 26% | 0% |  |
| NEARUSDT | 12% | 10% | 0% | 20% |  |
