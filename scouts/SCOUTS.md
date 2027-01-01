# UpScout / DownScout (hourly candles, 24-hour horizon) — forward record

Updated 2027-01-01 01:01 UTC. Predictions so far: 9199; scored (horizon passed): 8478. Current models trained to 2026-12-01; historical rows may use earlier models. Every prediction is written before its outcome is known. Information only: no bot trades these.

| Scout | forward AUC | flagged calls | hit rate when flagged | base rate | paper P&L of flags after costs |
|---|---|---|---|---|---|
| UpScout | 0.624 | 103 | 25.2% | 10.0% | +52 bp/trade |
| DownScout | 0.643 | 94 | 9.6% | 15.1% | -136 bp/trade |

Skill is real only if forward AUC stays above 0.55 and flagged hit rates stay above the base rate over hundreds of scored calls (history: UpScout AUC 0.61, DownScout 0.57 in 2025–26).

## What it said, and what came

| Scout | it said | it came | scored |
|---|---|---|---|
| UpScout | up to 10% | 2.7% | 1879 |
| UpScout | 10% to 20% | 11.3% | 5192 |
| UpScout | 20% to 30% | 14.3% | 1346 |
| DownScout | up to 10% | 7.8% | 2352 |
| DownScout | 10% to 20% | 16.6% | 5419 |
| DownScout | 20% to 30% | 30.2% | 639 |

## Latest call (2027-01-01T00:00 UTC)

| coin | says up move 24h | says down move 24h | says trend turns up | says trend turns down | flags |
|---|---|---|---|---|---|
| FILUSDT | 19% | 18% | 28% | 0% |  |
| TRXUSDT | 16% | 15% | 0% | 20% |  |
| NEARUSDT | 15% | 11% | 27% | 0% |  |
| UNIUSDT | 15% | 11% | 25% | 0% |  |
| ETHUSDT | 14% | 13% | 29% | 0% |  |
| BNBUSDT | 13% | 14% | 22% | 0% |  |
| ATOMUSDT | 13% | 17% | 28% | 0% |  |
| WIFUSDT | 12% | 13% | 20% | 0% |  |
| BTCUSDT | 11% | 12% | 25% | 0% |  |
| AAVEUSDT | 10% | 13% | 20% | 0% |  |
| BCHUSDT | 10% | 13% | 22% | 0% |  |
| TIAUSDT | 10% | 13% | 21% | 0% |  |
| SOLUSDT | 10% | 13% | 23% | 0% |  |
| LTCUSDT | 10% | 15% | 21% | 0% |  |
| XLMUSDT | 9% | 25% | 22% | 0% |  |
| ADAUSDT | 9% | 15% | 22% | 0% |  |
| SUIUSDT | 9% | 16% | 21% | 0% |  |
| SEIUSDT | 8% | 15% | 24% | 0% |  |
| AVAXUSDT | 8% | 19% | 20% | 0% |  |
| ETCUSDT | 8% | 17% | 20% | 0% |  |
| HBARUSDT | 8% | 26% | 20% | 0% |  |
| LINKUSDT | 8% | 19% | 20% | 0% |  |
| INJUSDT | 8% | 13% | 20% | 0% |  |
| XRPUSDT | 7% | 18% | 19% | 0% |  |
| DOGEUSDT | 7% | 16% | 19% | 0% |  |
| DOTUSDT | 7% | 15% | 20% | 0% |  |
| 1000PEPEUSDT | 7% | 16% | 16% | 0% |  |
| OPUSDT | 6% | 12% | 18% | 0% |  |
| APTUSDT | 6% | 18% | 17% | 0% |  |
| ARBUSDT | 6% | 19% | 17% | 0% |  |
