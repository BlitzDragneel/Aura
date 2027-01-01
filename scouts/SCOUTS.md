# UpScout / DownScout (hourly candles, 24-hour horizon) — forward record

Updated 2027-01-01 16:01 UTC. Predictions so far: 9649; scored (horizon passed): 8928. Current models trained to 2026-12-01; historical rows may use earlier models. Every prediction is written before its outcome is known. Information only: no bot trades these.

| Scout | forward AUC | flagged calls | hit rate when flagged | base rate | paper P&L of flags after costs |
|---|---|---|---|---|---|
| UpScout | 0.604 | 121 | 21.5% | 9.5% | -9 bp/trade |
| DownScout | 0.627 | 94 | 9.6% | 16.6% | -136 bp/trade |

Skill is real only if forward AUC stays above 0.55 and flagged hit rates stay above the base rate over hundreds of scored calls (history: UpScout AUC 0.61, DownScout 0.57 in 2025–26).

## What it said, and what came

| Scout | it said | it came | scored |
|---|---|---|---|
| UpScout | up to 10% | 2.7% | 1879 |
| UpScout | 10% to 20% | 10.9% | 5409 |
| UpScout | 20% to 30% | 12.3% | 1567 |
| DownScout | up to 10% | 7.8% | 2352 |
| DownScout | 10% to 20% | 18.8% | 5850 |
| DownScout | 20% to 30% | 29.6% | 658 |

## Latest call (2027-01-01T15:00 UTC)

| coin | says up move 24h | says down move 24h | says trend turns up | says trend turns down | flags |
|---|---|---|---|---|---|
| TRXUSDT | 19% | 16% | 0% | 20% |  |
| ETHUSDT | 16% | 12% | 0% | 23% |  |
| ADAUSDT | 15% | 14% | 0% | 25% |  |
| TIAUSDT | 15% | 16% | 0% | 28% |  |
| NEARUSDT | 15% | 13% | 0% | 26% |  |
| WIFUSDT | 14% | 11% | 0% | 23% |  |
| SEIUSDT | 13% | 11% | 0% | 21% |  |
| UNIUSDT | 13% | 9% | 0% | 20% |  |
| AAVEUSDT | 13% | 10% | 0% | 22% |  |
| ATOMUSDT | 13% | 12% | 0% | 24% |  |
| SUIUSDT | 13% | 9% | 0% | 19% |  |
| SOLUSDT | 13% | 10% | 0% | 20% |  |
| FILUSDT | 13% | 8% | 25% | 0% |  |
| ETCUSDT | 13% | 11% | 0% | 22% |  |
| INJUSDT | 12% | 10% | 0% | 23% |  |
| OPUSDT | 12% | 9% | 0% | 22% |  |
| DOTUSDT | 12% | 8% | 0% | 19% |  |
| AVAXUSDT | 12% | 8% | 0% | 18% |  |
| BNBUSDT | 11% | 9% | 22% | 0% |  |
| BCHUSDT | 11% | 8% | 0% | 20% |  |
| APTUSDT | 10% | 10% | 0% | 20% |  |
| LINKUSDT | 9% | 10% | 0% | 21% |  |
| BTCUSDT | 9% | 9% | 0% | 23% |  |
| LTCUSDT | 8% | 11% | 0% | 22% |  |
| DOGEUSDT | 8% | 12% | 0% | 21% |  |
| XRPUSDT | 8% | 11% | 0% | 20% |  |
| HBARUSDT | 8% | 11% | 0% | 22% |  |
| 1000PEPEUSDT | 7% | 17% | 18% | 0% |  |
| ARBUSDT | 7% | 13% | 0% | 20% |  |
| XLMUSDT | 7% | 10% | 0% | 20% |  |
