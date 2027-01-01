# UpScout / DownScout (hourly candles, 24-hour horizon) — forward record

Updated 2027-01-01 14:01 UTC. Predictions so far: 9589; scored (horizon passed): 8868. Current models trained to 2026-12-01; historical rows may use earlier models. Every prediction is written before its outcome is known. Information only: no bot trades these.

| Scout | forward AUC | flagged calls | hit rate when flagged | base rate | paper P&L of flags after costs |
|---|---|---|---|---|---|
| UpScout | 0.606 | 121 | 21.5% | 9.6% | -9 bp/trade |
| DownScout | 0.629 | 94 | 9.6% | 16.6% | -136 bp/trade |

Skill is real only if forward AUC stays above 0.55 and flagged hit rates stay above the base rate over hundreds of scored calls (history: UpScout AUC 0.61, DownScout 0.57 in 2025–26).

## What it said, and what came

| Scout | it said | it came | scored |
|---|---|---|---|
| UpScout | up to 10% | 2.7% | 1879 |
| UpScout | 10% to 20% | 11.0% | 5363 |
| UpScout | 20% to 30% | 12.4% | 1553 |
| DownScout | up to 10% | 7.8% | 2352 |
| DownScout | 10% to 20% | 18.8% | 5807 |
| DownScout | 20% to 30% | 30.4% | 641 |

## Latest call (2027-01-01T13:00 UTC)

| coin | says up move 24h | says down move 24h | says trend turns up | says trend turns down | flags |
|---|---|---|---|---|---|
| TRXUSDT | 22% | 14% | 0% | 20% |  |
| ADAUSDT | 20% | 20% | 0% | 29% |  |
| TIAUSDT | 19% | 20% | 0% | 30% |  |
| NEARUSDT | 19% | 16% | 0% | 27% |  |
| SEIUSDT | 18% | 17% | 0% | 27% |  |
| ETHUSDT | 16% | 14% | 0% | 25% |  |
| ETCUSDT | 16% | 15% | 0% | 23% |  |
| ATOMUSDT | 16% | 15% | 0% | 27% |  |
| WIFUSDT | 15% | 18% | 0% | 28% |  |
| FILUSDT | 15% | 13% | 0% | 25% |  |
| SOLUSDT | 15% | 14% | 0% | 23% |  |
| UNIUSDT | 15% | 14% | 0% | 24% |  |
| SUIUSDT | 14% | 15% | 0% | 24% |  |
| OPUSDT | 14% | 16% | 0% | 25% |  |
| INJUSDT | 14% | 14% | 0% | 27% |  |
| APTUSDT | 14% | 14% | 0% | 25% |  |
| DOTUSDT | 14% | 17% | 0% | 26% |  |
| AAVEUSDT | 14% | 13% | 0% | 23% |  |
| AVAXUSDT | 14% | 15% | 0% | 26% |  |
| BCHUSDT | 14% | 14% | 0% | 23% |  |
| LINKUSDT | 13% | 15% | 0% | 25% |  |
| BNBUSDT | 13% | 10% | 0% | 20% |  |
| DOGEUSDT | 12% | 12% | 0% | 24% |  |
| LTCUSDT | 11% | 14% | 0% | 25% |  |
| BTCUSDT | 9% | 8% | 0% | 19% |  |
| ARBUSDT | 9% | 13% | 0% | 26% |  |
| XLMUSDT | 9% | 13% | 0% | 23% |  |
| 1000PEPEUSDT | 9% | 19% | 0% | 31% |  |
| XRPUSDT | 8% | 12% | 0% | 21% |  |
| HBARUSDT | 8% | 14% | 0% | 27% |  |
