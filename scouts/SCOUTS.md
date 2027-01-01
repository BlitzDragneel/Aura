# UpScout / DownScout (hourly candles, 24-hour horizon) — forward record

Updated 2027-01-01 23:39 UTC. Predictions so far: 9859; scored (horizon passed): 9138. Current models trained to 2026-12-01; historical rows may use earlier models. Every prediction is written before its outcome is known. Information only: no bot trades these.

| Scout | forward AUC | flagged calls | hit rate when flagged | base rate | paper P&L of flags after costs |
|---|---|---|---|---|---|
| UpScout | 0.597 | 121 | 21.5% | 9.6% | -9 bp/trade |
| DownScout | 0.619 | 95 | 9.5% | 16.4% | -138 bp/trade |

Skill is real only if forward AUC stays above 0.55 and flagged hit rates stay above the base rate over hundreds of scored calls (history: UpScout AUC 0.61, DownScout 0.57 in 2025–26).

## What it said, and what came

| Scout | it said | it came | scored |
|---|---|---|---|
| UpScout | up to 10% | 2.9% | 1888 |
| UpScout | 10% to 20% | 11.0% | 5603 |
| UpScout | 20% to 30% | 12.2% | 1574 |
| DownScout | up to 10% | 7.8% | 2352 |
| DownScout | 10% to 20% | 18.6% | 5979 |
| DownScout | 20% to 30% | 27.2% | 739 |

## Latest call (2027-01-01T22:00 UTC)

| coin | says up move 24h | says down move 24h | says trend turns up | says trend turns down | flags |
|---|---|---|---|---|---|
| NEARUSDT | 16% | 12% | 0% | 25% |  |
| TRXUSDT | 15% | 16% | 30% | 0% |  |
| DOGEUSDT | 11% | 22% | 26% | 0% |  |
| ARBUSDT | 10% | 20% | 30% | 0% |  |
| XLMUSDT | 10% | 16% | 0% | 21% |  |
| TIAUSDT | 10% | 15% | 28% | 0% |  |
| BNBUSDT | 10% | 15% | 22% | 0% |  |
| UNIUSDT | 9% | 11% | 21% | 0% |  |
| XRPUSDT | 9% | 18% | 0% | 21% |  |
| APTUSDT | 9% | 23% | 24% | 0% |  |
| AVAXUSDT | 9% | 21% | 0% | 19% |  |
| BTCUSDT | 8% | 13% | 22% | 0% |  |
| SOLUSDT | 8% | 13% | 26% | 0% |  |
| ETHUSDT | 8% | 12% | 24% | 0% |  |
| INJUSDT | 8% | 24% | 0% | 23% |  |
| ADAUSDT | 8% | 19% | 0% | 19% |  |
| BCHUSDT | 8% | 12% | 22% | 0% |  |
| ETCUSDT | 8% | 20% | 0% | 20% |  |
| LINKUSDT | 8% | 20% | 21% | 0% |  |
| OPUSDT | 8% | 15% | 23% | 0% |  |
| DOTUSDT | 8% | 19% | 25% | 0% |  |
| LTCUSDT | 7% | 16% | 0% | 24% |  |
| ATOMUSDT | 7% | 17% | 24% | 0% |  |
| HBARUSDT | 7% | 17% | 22% | 0% |  |
| 1000PEPEUSDT | 7% | 24% | 22% | 0% |  |
| WIFUSDT | 7% | 14% | 0% | 16% |  |
| AAVEUSDT | 7% | 13% | 0% | 20% |  |
| SEIUSDT | 7% | 19% | 24% | 0% |  |
| SUIUSDT | 7% | 16% | 0% | 20% |  |
| FILUSDT | 7% | 14% | 22% | 0% |  |
