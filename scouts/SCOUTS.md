# UpScout / DownScout (hourly candles, 24-hour horizon) — forward record

Updated 2027-01-01 04:01 UTC. Predictions so far: 9289; scored (horizon passed): 8568. Current models trained to 2026-12-01; historical rows may use earlier models. Every prediction is written before its outcome is known. Information only: no bot trades these.

| Scout | forward AUC | flagged calls | hit rate when flagged | base rate | paper P&L of flags after costs |
|---|---|---|---|---|---|
| UpScout | 0.619 | 105 | 24.8% | 9.9% | +44 bp/trade |
| DownScout | 0.638 | 94 | 9.6% | 15.7% | -136 bp/trade |

Skill is real only if forward AUC stays above 0.55 and flagged hit rates stay above the base rate over hundreds of scored calls (history: UpScout AUC 0.61, DownScout 0.57 in 2025–26).

## What it said, and what came

| Scout | it said | it came | scored |
|---|---|---|---|
| UpScout | up to 10% | 2.7% | 1879 |
| UpScout | 10% to 20% | 11.2% | 5221 |
| UpScout | 20% to 30% | 13.7% | 1406 |
| DownScout | up to 10% | 7.8% | 2352 |
| DownScout | 10% to 20% | 17.5% | 5509 |
| DownScout | 20% to 30% | 30.2% | 639 |

## Latest call (2027-01-01T03:00 UTC)

| coin | says up move 24h | says down move 24h | says trend turns up | says trend turns down | flags |
|---|---|---|---|---|---|
| TRXUSDT | 21% | 13% | 32% | 0% |  |
| FILUSDT | 19% | 17% | 24% | 0% |  |
| UNIUSDT | 15% | 11% | 27% | 0% |  |
| ATOMUSDT | 14% | 15% | 28% | 0% |  |
| NEARUSDT | 14% | 11% | 26% | 0% |  |
| BNBUSDT | 13% | 13% | 24% | 0% |  |
| ETHUSDT | 13% | 11% | 28% | 0% |  |
| TIAUSDT | 12% | 13% | 22% | 0% |  |
| SEIUSDT | 11% | 13% | 24% | 0% |  |
| WIFUSDT | 11% | 12% | 21% | 0% |  |
| BTCUSDT | 11% | 11% | 25% | 0% |  |
| BCHUSDT | 10% | 13% | 22% | 0% |  |
| SOLUSDT | 9% | 13% | 22% | 0% |  |
| LTCUSDT | 9% | 16% | 22% | 0% |  |
| AAVEUSDT | 9% | 12% | 20% | 0% |  |
| DOTUSDT | 8% | 14% | 19% | 0% |  |
| DOGEUSDT | 8% | 16% | 18% | 0% |  |
| INJUSDT | 8% | 12% | 18% | 0% |  |
| XLMUSDT | 8% | 22% | 20% | 0% |  |
| AVAXUSDT | 7% | 20% | 21% | 0% |  |
| ADAUSDT | 7% | 14% | 17% | 0% |  |
| ETCUSDT | 7% | 17% | 19% | 0% |  |
| ARBUSDT | 7% | 24% | 19% | 0% |  |
| XRPUSDT | 7% | 17% | 18% | 0% |  |
| LINKUSDT | 7% | 18% | 20% | 0% |  |
| HBARUSDT | 7% | 26% | 17% | 0% |  |
| SUIUSDT | 7% | 15% | 18% | 0% |  |
| 1000PEPEUSDT | 7% | 15% | 13% | 0% |  |
| OPUSDT | 6% | 12% | 15% | 0% |  |
| APTUSDT | 6% | 18% | 16% | 0% |  |
