# UpScout / DownScout (hourly candles, 24-hour horizon) — forward record

Updated 2027-01-01 05:01 UTC. Predictions so far: 9319; scored (horizon passed): 8598. Current models trained to 2026-12-01; historical rows may use earlier models. Every prediction is written before its outcome is known. Information only: no bot trades these.

| Scout | forward AUC | flagged calls | hit rate when flagged | base rate | paper P&L of flags after costs |
|---|---|---|---|---|---|
| UpScout | 0.617 | 111 | 23.4% | 9.8% | +20 bp/trade |
| DownScout | 0.635 | 94 | 9.6% | 15.9% | -136 bp/trade |

Skill is real only if forward AUC stays above 0.55 and flagged hit rates stay above the base rate over hundreds of scored calls (history: UpScout AUC 0.61, DownScout 0.57 in 2025–26).

## What it said, and what came

| Scout | it said | it came | scored |
|---|---|---|---|
| UpScout | up to 10% | 2.7% | 1879 |
| UpScout | 10% to 20% | 11.2% | 5227 |
| UpScout | 20% to 30% | 13.5% | 1427 |
| DownScout | up to 10% | 7.8% | 2352 |
| DownScout | 10% to 20% | 17.9% | 5539 |
| DownScout | 20% to 30% | 30.2% | 639 |

## Latest call (2027-01-01T04:00 UTC)

| coin | says up move 24h | says down move 24h | says trend turns up | says trend turns down | flags |
|---|---|---|---|---|---|
| FILUSDT | 17% | 15% | 0% | 25% |  |
| TRXUSDT | 17% | 11% | 28% | 0% |  |
| UNIUSDT | 15% | 11% | 28% | 0% |  |
| NEARUSDT | 14% | 11% | 25% | 0% |  |
| ETHUSDT | 13% | 11% | 28% | 0% |  |
| TIAUSDT | 13% | 12% | 23% | 0% |  |
| ATOMUSDT | 13% | 14% | 29% | 0% |  |
| BNBUSDT | 12% | 13% | 21% | 0% |  |
| WIFUSDT | 11% | 11% | 20% | 0% |  |
| SEIUSDT | 11% | 13% | 25% | 0% |  |
| BTCUSDT | 10% | 11% | 25% | 0% |  |
| BCHUSDT | 9% | 12% | 19% | 0% |  |
| AAVEUSDT | 9% | 13% | 18% | 0% |  |
| SOLUSDT | 9% | 12% | 22% | 0% |  |
| XLMUSDT | 9% | 23% | 19% | 0% |  |
| LTCUSDT | 8% | 17% | 22% | 0% |  |
| INJUSDT | 8% | 13% | 20% | 0% |  |
| DOTUSDT | 8% | 13% | 17% | 0% |  |
| DOGEUSDT | 8% | 16% | 20% | 0% |  |
| XRPUSDT | 8% | 15% | 17% | 0% |  |
| AVAXUSDT | 8% | 18% | 18% | 0% |  |
| ETCUSDT | 8% | 17% | 19% | 0% |  |
| ARBUSDT | 8% | 24% | 16% | 0% |  |
| OPUSDT | 8% | 13% | 13% | 0% |  |
| 1000PEPEUSDT | 7% | 14% | 13% | 0% |  |
| ADAUSDT | 7% | 14% | 20% | 0% |  |
| HBARUSDT | 7% | 26% | 16% | 0% |  |
| APTUSDT | 7% | 19% | 16% | 0% |  |
| LINKUSDT | 7% | 18% | 18% | 0% |  |
| SUIUSDT | 7% | 15% | 16% | 0% |  |
