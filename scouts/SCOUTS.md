# UpScout / DownScout (hourly candles, 24-hour horizon) — forward record

Updated 2027-01-01 08:21 UTC. Predictions so far: 9409; scored (horizon passed): 8688. Current models trained to 2026-12-01; historical rows may use earlier models. Every prediction is written before its outcome is known. Information only: no bot trades these.

| Scout | forward AUC | flagged calls | hit rate when flagged | base rate | paper P&L of flags after costs |
|---|---|---|---|---|---|
| UpScout | 0.613 | 114 | 22.8% | 9.7% | +12 bp/trade |
| DownScout | 0.632 | 94 | 9.6% | 16.4% | -136 bp/trade |

Skill is real only if forward AUC stays above 0.55 and flagged hit rates stay above the base rate over hundreds of scored calls (history: UpScout AUC 0.61, DownScout 0.57 in 2025–26).

## What it said, and what came

| Scout | it said | it came | scored |
|---|---|---|---|
| UpScout | up to 10% | 2.7% | 1879 |
| UpScout | 10% to 20% | 11.1% | 5273 |
| UpScout | 20% to 30% | 13.1% | 1469 |
| DownScout | up to 10% | 7.8% | 2352 |
| DownScout | 10% to 20% | 18.5% | 5628 |
| DownScout | 20% to 30% | 30.3% | 640 |

## Latest call (2027-01-01T07:00 UTC)

| coin | says up move 24h | says down move 24h | says trend turns up | says trend turns down | flags |
|---|---|---|---|---|---|
| TRXUSDT | 19% | 12% | 30% | 0% |  |
| FILUSDT | 19% | 17% | 0% | 20% |  |
| NEARUSDT | 18% | 14% | 28% | 0% |  |
| TIAUSDT | 18% | 19% | 0% | 29% |  |
| ATOMUSDT | 15% | 17% | 22% | 0% |  |
| SEIUSDT | 15% | 15% | 0% | 20% |  |
| ETHUSDT | 15% | 11% | 26% | 0% |  |
| UNIUSDT | 14% | 11% | 24% | 0% |  |
| BNBUSDT | 13% | 12% | 0% | 13% |  |
| WIFUSDT | 12% | 13% | 0% | 17% |  |
| SUIUSDT | 12% | 14% | 0% | 17% |  |
| ADAUSDT | 12% | 12% | 20% | 0% |  |
| SOLUSDT | 12% | 13% | 0% | 15% |  |
| BTCUSDT | 12% | 8% | 22% | 0% |  |
| OPUSDT | 11% | 14% | 0% | 24% |  |
| DOTUSDT | 10% | 11% | 0% | 17% |  |
| BCHUSDT | 10% | 11% | 20% | 0% |  |
| LTCUSDT | 10% | 16% | 19% | 0% |  |
| ETCUSDT | 10% | 15% | 19% | 0% |  |
| XLMUSDT | 10% | 18% | 20% | 0% |  |
| AAVEUSDT | 9% | 12% | 0% | 15% |  |
| DOGEUSDT | 9% | 14% | 17% | 0% |  |
| APTUSDT | 9% | 16% | 18% | 0% |  |
| AVAXUSDT | 9% | 16% | 16% | 0% |  |
| INJUSDT | 8% | 12% | 15% | 0% |  |
| 1000PEPEUSDT | 8% | 11% | 12% | 0% |  |
| ARBUSDT | 7% | 17% | 13% | 0% |  |
| HBARUSDT | 7% | 19% | 12% | 0% |  |
| LINKUSDT | 7% | 15% | 15% | 0% |  |
| XRPUSDT | 7% | 12% | 0% | 18% |  |
