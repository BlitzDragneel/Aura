# UpScout / DownScout (hourly candles, 24-hour horizon) — forward record

Updated 2026-12-28 20:01 UTC. Predictions so far: 6889; scored (horizon passed): 6168. Current models trained to 2026-12-01; historical rows may use earlier models. Every prediction is written before its outcome is known. Information only: no bot trades these.

| Scout | forward AUC | flagged calls | hit rate when flagged | base rate | paper P&L of flags after costs |
|---|---|---|---|---|---|
| UpScout | 0.594 | 53 | 15.1% | 6.2% | +3 bp/trade |
| DownScout | 0.697 | 94 | 9.6% | 18.5% | -136 bp/trade |

Skill is real only if forward AUC stays above 0.55 and flagged hit rates stay above the base rate over hundreds of scored calls (history: UpScout AUC 0.61, DownScout 0.57 in 2025–26).

## What it said, and what came

| Scout | it said | it came | scored |
|---|---|---|---|
| UpScout | up to 10% | 2.7% | 1879 |
| UpScout | 10% to 20% | 7.7% | 3546 |
| UpScout | 20% to 30% | 7.7% | 710 |
| DownScout | up to 10% | 7.8% | 2347 |
| DownScout | 10% to 20% | 24.1% | 3226 |
| DownScout | 20% to 30% | 34.0% | 527 |

## Latest call (2026-12-28T19:00 UTC)

| coin | says up move 24h | says down move 24h | says trend turns up | says trend turns down | flags |
|---|---|---|---|---|---|
| TRXUSDT | 24% | 15% | 38% | 0% |  |
| LTCUSDT | 23% | 14% | 35% | 0% |  |
| DOTUSDT | 22% | 12% | 33% | 0% |  |
| ATOMUSDT | 22% | 16% | 31% | 0% |  |
| FILUSDT | 21% | 14% | 40% | 0% |  |
| AVAXUSDT | 21% | 16% | 29% | 0% |  |
| SEIUSDT | 20% | 15% | 33% | 0% |  |
| APTUSDT | 18% | 14% | 32% | 0% |  |
| XLMUSDT | 18% | 16% | 29% | 0% |  |
| BTCUSDT | 18% | 13% | 0% | 21% |  |
| LINKUSDT | 18% | 16% | 34% | 0% |  |
| SUIUSDT | 18% | 16% | 32% | 0% |  |
| 1000PEPEUSDT | 17% | 13% | 35% | 0% |  |
| ARBUSDT | 17% | 13% | 25% | 0% |  |
| HBARUSDT | 17% | 14% | 31% | 0% |  |
| TIAUSDT | 17% | 13% | 30% | 0% |  |
| ETCUSDT | 17% | 15% | 31% | 0% |  |
| XRPUSDT | 17% | 14% | 30% | 0% |  |
| WIFUSDT | 15% | 12% | 31% | 0% |  |
| DOGEUSDT | 15% | 16% | 28% | 0% |  |
| ETHUSDT | 15% | 13% | 26% | 0% |  |
| BNBUSDT | 15% | 13% | 24% | 0% |  |
| BCHUSDT | 14% | 12% | 24% | 0% |  |
| AAVEUSDT | 14% | 11% | 28% | 0% |  |
| OPUSDT | 14% | 14% | 27% | 0% |  |
| ADAUSDT | 14% | 13% | 25% | 0% |  |
| UNIUSDT | 13% | 10% | 24% | 0% |  |
| SOLUSDT | 13% | 12% | 0% | 23% |  |
| NEARUSDT | 13% | 11% | 24% | 0% |  |
| INJUSDT | 12% | 12% | 27% | 0% |  |
