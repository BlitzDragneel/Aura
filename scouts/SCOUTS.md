# UpScout / DownScout (hourly candles, 24-hour horizon) — forward record

Updated 2026-12-30 13:01 UTC. Predictions so far: 8119; scored (horizon passed): 7398. Current models trained to 2026-12-01; historical rows may use earlier models. Every prediction is written before its outcome is known. Information only: no bot trades these.

| Scout | forward AUC | flagged calls | hit rate when flagged | base rate | paper P&L of flags after costs |
|---|---|---|---|---|---|
| UpScout | 0.565 | 61 | 13.1% | 6.8% | -1 bp/trade |
| DownScout | 0.670 | 94 | 9.6% | 16.7% | -136 bp/trade |

Skill is real only if forward AUC stays above 0.55 and flagged hit rates stay above the base rate over hundreds of scored calls (history: UpScout AUC 0.61, DownScout 0.57 in 2025–26).

## What it said, and what came

| Scout | it said | it came | scored |
|---|---|---|---|
| UpScout | up to 10% | 2.7% | 1879 |
| UpScout | 10% to 20% | 8.3% | 4554 |
| UpScout | 20% to 30% | 7.3% | 930 |
| DownScout | up to 10% | 7.8% | 2352 |
| DownScout | 10% to 20% | 19.7% | 4395 |
| DownScout | 20% to 30% | 31.7% | 583 |

## Latest call (2026-12-30T12:00 UTC)

| coin | says up move 24h | says down move 24h | says trend turns up | says trend turns down | flags |
|---|---|---|---|---|---|
| DOGEUSDT | 34% | 15% | 0% | 25% | UP |
| ETCUSDT | 30% | 17% | 0% | 24% | UP |
| LINKUSDT | 28% | 17% | 0% | 23% |  |
| APTUSDT | 27% | 16% | 0% | 24% |  |
| SEIUSDT | 25% | 15% | 0% | 25% |  |
| LTCUSDT | 25% | 18% | 0% | 22% |  |
| TRXUSDT | 25% | 18% | 31% | 0% |  |
| ATOMUSDT | 24% | 16% | 0% | 24% |  |
| ARBUSDT | 24% | 16% | 0% | 23% |  |
| SUIUSDT | 24% | 15% | 0% | 24% |  |
| ADAUSDT | 23% | 14% | 0% | 23% |  |
| DOTUSDT | 23% | 15% | 0% | 22% |  |
| AVAXUSDT | 22% | 16% | 0% | 23% |  |
| OPUSDT | 22% | 18% | 0% | 29% |  |
| BCHUSDT | 22% | 16% | 0% | 25% |  |
| NEARUSDT | 22% | 17% | 0% | 27% |  |
| 1000PEPEUSDT | 22% | 17% | 0% | 26% |  |
| TIAUSDT | 21% | 16% | 0% | 26% |  |
| XRPUSDT | 21% | 15% | 0% | 22% |  |
| INJUSDT | 20% | 15% | 0% | 27% |  |
| XLMUSDT | 20% | 18% | 27% | 0% |  |
| SOLUSDT | 19% | 17% | 0% | 27% |  |
| BNBUSDT | 19% | 17% | 0% | 26% |  |
| AAVEUSDT | 19% | 15% | 0% | 23% |  |
| FILUSDT | 19% | 14% | 0% | 26% |  |
| WIFUSDT | 18% | 17% | 0% | 27% |  |
| HBARUSDT | 17% | 16% | 0% | 23% |  |
| ETHUSDT | 17% | 16% | 0% | 28% |  |
| UNIUSDT | 17% | 16% | 0% | 26% |  |
| BTCUSDT | 14% | 17% | 0% | 29% |  |
