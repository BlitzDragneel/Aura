# UpScout / DownScout (hourly candles, 24-hour horizon) — forward record

Updated 2027-01-01 13:01 UTC. Predictions so far: 9559; scored (horizon passed): 8838. Current models trained to 2026-12-01; historical rows may use earlier models. Every prediction is written before its outcome is known. Information only: no bot trades these.

| Scout | forward AUC | flagged calls | hit rate when flagged | base rate | paper P&L of flags after costs |
|---|---|---|---|---|---|
| UpScout | 0.607 | 120 | 21.7% | 9.6% | -7 bp/trade |
| DownScout | 0.629 | 94 | 9.6% | 16.6% | -136 bp/trade |

Skill is real only if forward AUC stays above 0.55 and flagged hit rates stay above the base rate over hundreds of scored calls (history: UpScout AUC 0.61, DownScout 0.57 in 2025–26).

## What it said, and what came

| Scout | it said | it came | scored |
|---|---|---|---|
| UpScout | up to 10% | 2.7% | 1879 |
| UpScout | 10% to 20% | 11.0% | 5348 |
| UpScout | 20% to 30% | 12.5% | 1539 |
| DownScout | up to 10% | 7.8% | 2352 |
| DownScout | 10% to 20% | 18.8% | 5777 |
| DownScout | 20% to 30% | 30.4% | 641 |

## Latest call (2027-01-01T12:00 UTC)

| coin | says up move 24h | says down move 24h | says trend turns up | says trend turns down | flags |
|---|---|---|---|---|---|
| TRXUSDT | 24% | 16% | 0% | 19% |  |
| TIAUSDT | 21% | 22% | 0% | 30% |  |
| NEARUSDT | 19% | 16% | 0% | 28% |  |
| FILUSDT | 17% | 14% | 0% | 21% |  |
| SEIUSDT | 16% | 18% | 0% | 27% |  |
| ATOMUSDT | 16% | 17% | 0% | 27% |  |
| ADAUSDT | 16% | 19% | 0% | 26% |  |
| ETHUSDT | 15% | 12% | 0% | 22% |  |
| SOLUSDT | 15% | 14% | 0% | 20% |  |
| OPUSDT | 15% | 16% | 0% | 24% |  |
| UNIUSDT | 15% | 12% | 0% | 22% |  |
| ETCUSDT | 14% | 14% | 0% | 22% |  |
| AAVEUSDT | 14% | 13% | 0% | 21% |  |
| BCHUSDT | 13% | 12% | 0% | 20% |  |
| WIFUSDT | 13% | 15% | 0% | 22% |  |
| APTUSDT | 12% | 14% | 0% | 23% |  |
| INJUSDT | 12% | 13% | 0% | 24% |  |
| DOTUSDT | 12% | 14% | 0% | 22% |  |
| SUIUSDT | 12% | 13% | 0% | 20% |  |
| BNBUSDT | 11% | 9% | 0% | 19% |  |
| AVAXUSDT | 10% | 12% | 0% | 21% |  |
| DOGEUSDT | 10% | 12% | 0% | 21% |  |
| LINKUSDT | 10% | 14% | 0% | 22% |  |
| BTCUSDT | 9% | 9% | 0% | 19% |  |
| 1000PEPEUSDT | 9% | 19% | 0% | 24% |  |
| LTCUSDT | 8% | 14% | 17% | 0% |  |
| ARBUSDT | 8% | 13% | 0% | 27% |  |
| HBARUSDT | 7% | 16% | 0% | 24% |  |
| XLMUSDT | 7% | 13% | 0% | 19% |  |
| XRPUSDT | 7% | 11% | 0% | 20% |  |
