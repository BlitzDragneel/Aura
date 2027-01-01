# UpScout / DownScout (hourly candles, 24-hour horizon) — forward record

Updated 2027-01-01 12:01 UTC. Predictions so far: 9529; scored (horizon passed): 8808. Current models trained to 2026-12-01; historical rows may use earlier models. Every prediction is written before its outcome is known. Information only: no bot trades these.

| Scout | forward AUC | flagged calls | hit rate when flagged | base rate | paper P&L of flags after costs |
|---|---|---|---|---|---|
| UpScout | 0.608 | 119 | 21.8% | 9.6% | -6 bp/trade |
| DownScout | 0.630 | 94 | 9.6% | 16.6% | -136 bp/trade |

Skill is real only if forward AUC stays above 0.55 and flagged hit rates stay above the base rate over hundreds of scored calls (history: UpScout AUC 0.61, DownScout 0.57 in 2025–26).

## What it said, and what came

| Scout | it said | it came | scored |
|---|---|---|---|
| UpScout | up to 10% | 2.7% | 1879 |
| UpScout | 10% to 20% | 11.0% | 5332 |
| UpScout | 20% to 30% | 12.6% | 1526 |
| DownScout | up to 10% | 7.8% | 2352 |
| DownScout | 10% to 20% | 18.8% | 5747 |
| DownScout | 20% to 30% | 30.4% | 641 |

## Latest call (2027-01-01T11:00 UTC)

| coin | says up move 24h | says down move 24h | says trend turns up | says trend turns down | flags |
|---|---|---|---|---|---|
| TRXUSDT | 24% | 15% | 0% | 19% |  |
| TIAUSDT | 21% | 22% | 0% | 30% |  |
| NEARUSDT | 20% | 16% | 0% | 27% |  |
| FILUSDT | 18% | 15% | 0% | 20% |  |
| ADAUSDT | 17% | 21% | 0% | 26% |  |
| ETHUSDT | 16% | 15% | 0% | 22% |  |
| SOLUSDT | 16% | 15% | 0% | 20% |  |
| ETCUSDT | 15% | 16% | 0% | 23% |  |
| SEIUSDT | 15% | 19% | 0% | 26% |  |
| ATOMUSDT | 15% | 15% | 0% | 24% |  |
| UNIUSDT | 15% | 12% | 0% | 20% |  |
| BCHUSDT | 14% | 14% | 0% | 18% |  |
| SUIUSDT | 14% | 15% | 0% | 21% |  |
| WIFUSDT | 14% | 16% | 0% | 23% |  |
| OPUSDT | 14% | 15% | 0% | 24% |  |
| APTUSDT | 14% | 15% | 0% | 22% |  |
| BNBUSDT | 14% | 13% | 0% | 18% |  |
| AAVEUSDT | 13% | 15% | 0% | 21% |  |
| DOTUSDT | 12% | 15% | 0% | 22% |  |
| DOGEUSDT | 12% | 15% | 0% | 22% |  |
| AVAXUSDT | 12% | 15% | 0% | 23% |  |
| LINKUSDT | 11% | 16% | 0% | 22% |  |
| INJUSDT | 10% | 14% | 16% | 0% |  |
| LTCUSDT | 10% | 15% | 19% | 0% |  |
| BTCUSDT | 10% | 10% | 0% | 19% |  |
| 1000PEPEUSDT | 9% | 14% | 0% | 24% |  |
| HBARUSDT | 9% | 18% | 0% | 25% |  |
| ARBUSDT | 8% | 15% | 0% | 26% |  |
| XLMUSDT | 8% | 15% | 0% | 23% |  |
| XRPUSDT | 7% | 11% | 0% | 20% |  |
