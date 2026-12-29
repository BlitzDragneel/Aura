# UpScout / DownScout (hourly candles, 24-hour horizon) — forward record

Updated 2026-12-29 00:01 UTC. Predictions so far: 7009; scored (horizon passed): 6288. Current models trained to 2026-12-01; historical rows may use earlier models. Every prediction is written before its outcome is known. Information only: no bot trades these.

| Scout | forward AUC | flagged calls | hit rate when flagged | base rate | paper P&L of flags after costs |
|---|---|---|---|---|---|
| UpScout | 0.587 | 53 | 15.1% | 6.1% | +3 bp/trade |
| DownScout | 0.698 | 94 | 9.6% | 19.0% | -136 bp/trade |

Skill is real only if forward AUC stays above 0.55 and flagged hit rates stay above the base rate over hundreds of scored calls (history: UpScout AUC 0.61, DownScout 0.57 in 2025–26).

## What it said, and what came

| Scout | it said | it came | scored |
|---|---|---|---|
| UpScout | up to 10% | 2.7% | 1879 |
| UpScout | 10% to 20% | 7.5% | 3639 |
| UpScout | 20% to 30% | 7.5% | 737 |
| DownScout | up to 10% | 7.8% | 2347 |
| DownScout | 10% to 20% | 24.7% | 3338 |
| DownScout | 20% to 30% | 34.4% | 535 |

## Latest call (2026-12-28T23:00 UTC)

| coin | says up move 24h | says down move 24h | says trend turns up | says trend turns down | flags |
|---|---|---|---|---|---|
| LTCUSDT | 25% | 14% | 32% | 0% |  |
| AAVEUSDT | 24% | 15% | 0% | 26% |  |
| TRXUSDT | 23% | 15% | 37% | 0% |  |
| XLMUSDT | 23% | 14% | 29% | 0% |  |
| DOTUSDT | 23% | 12% | 0% | 22% |  |
| FILUSDT | 22% | 12% | 31% | 0% |  |
| UNIUSDT | 21% | 14% | 0% | 27% |  |
| SEIUSDT | 21% | 14% | 32% | 0% |  |
| LINKUSDT | 20% | 15% | 33% | 0% |  |
| APTUSDT | 20% | 13% | 31% | 0% |  |
| AVAXUSDT | 20% | 14% | 0% | 23% |  |
| HBARUSDT | 20% | 14% | 0% | 24% |  |
| ATOMUSDT | 19% | 14% | 0% | 19% |  |
| ETCUSDT | 19% | 15% | 31% | 0% |  |
| SOLUSDT | 19% | 14% | 0% | 28% |  |
| SUIUSDT | 19% | 15% | 33% | 0% |  |
| ARBUSDT | 18% | 12% | 0% | 22% |  |
| ETHUSDT | 18% | 14% | 0% | 25% |  |
| BNBUSDT | 18% | 14% | 0% | 26% |  |
| 1000PEPEUSDT | 18% | 16% | 35% | 0% |  |
| XRPUSDT | 17% | 12% | 33% | 0% |  |
| NEARUSDT | 17% | 12% | 0% | 24% |  |
| ADAUSDT | 17% | 13% | 27% | 0% |  |
| BTCUSDT | 17% | 15% | 0% | 28% |  |
| TIAUSDT | 17% | 13% | 32% | 0% |  |
| OPUSDT | 16% | 12% | 0% | 25% |  |
| WIFUSDT | 16% | 13% | 30% | 0% |  |
| BCHUSDT | 16% | 13% | 0% | 25% |  |
| DOGEUSDT | 15% | 13% | 0% | 24% |  |
| INJUSDT | 14% | 12% | 0% | 27% |  |
