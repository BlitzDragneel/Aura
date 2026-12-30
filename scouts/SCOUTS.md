# UpScout / DownScout (hourly candles, 24-hour horizon) — forward record

Updated 2026-12-30 12:01 UTC. Predictions so far: 8089; scored (horizon passed): 7368. Current models trained to 2026-12-01; historical rows may use earlier models. Every prediction is written before its outcome is known. Information only: no bot trades these.

| Scout | forward AUC | flagged calls | hit rate when flagged | base rate | paper P&L of flags after costs |
|---|---|---|---|---|---|
| UpScout | 0.566 | 61 | 13.1% | 6.7% | -1 bp/trade |
| DownScout | 0.670 | 94 | 9.6% | 16.8% | -136 bp/trade |

Skill is real only if forward AUC stays above 0.55 and flagged hit rates stay above the base rate over hundreds of scored calls (history: UpScout AUC 0.61, DownScout 0.57 in 2025–26).

## What it said, and what came

| Scout | it said | it came | scored |
|---|---|---|---|
| UpScout | up to 10% | 2.7% | 1879 |
| UpScout | 10% to 20% | 8.3% | 4529 |
| UpScout | 20% to 30% | 7.4% | 925 |
| DownScout | up to 10% | 7.8% | 2352 |
| DownScout | 10% to 20% | 19.8% | 4365 |
| DownScout | 20% to 30% | 31.7% | 583 |

## Latest call (2026-12-30T11:00 UTC)

| coin | says up move 24h | says down move 24h | says trend turns up | says trend turns down | flags |
|---|---|---|---|---|---|
| DOGEUSDT | 38% | 17% | 0% | 25% | UP |
| ETCUSDT | 32% | 17% | 0% | 23% | UP |
| OPUSDT | 29% | 20% | 0% | 28% | UP |
| LTCUSDT | 28% | 18% | 0% | 23% |  |
| ARBUSDT | 27% | 16% | 0% | 24% |  |
| LINKUSDT | 27% | 16% | 0% | 23% |  |
| SEIUSDT | 26% | 15% | 0% | 24% |  |
| ADAUSDT | 26% | 16% | 0% | 23% |  |
| AVAXUSDT | 25% | 16% | 0% | 23% |  |
| SUIUSDT | 24% | 16% | 0% | 23% |  |
| APTUSDT | 24% | 14% | 0% | 23% |  |
| ATOMUSDT | 24% | 17% | 0% | 23% |  |
| TRXUSDT | 24% | 17% | 32% | 0% |  |
| BCHUSDT | 23% | 16% | 0% | 24% |  |
| 1000PEPEUSDT | 23% | 15% | 0% | 26% |  |
| NEARUSDT | 23% | 17% | 0% | 25% |  |
| DOTUSDT | 22% | 16% | 0% | 22% |  |
| XLMUSDT | 22% | 19% | 26% | 0% |  |
| INJUSDT | 22% | 15% | 0% | 24% |  |
| TIAUSDT | 22% | 16% | 0% | 26% |  |
| XRPUSDT | 22% | 15% | 0% | 22% |  |
| FILUSDT | 22% | 14% | 0% | 26% |  |
| HBARUSDT | 21% | 17% | 25% | 0% |  |
| SOLUSDT | 21% | 17% | 0% | 28% |  |
| BNBUSDT | 20% | 18% | 0% | 26% |  |
| AAVEUSDT | 20% | 15% | 0% | 23% |  |
| WIFUSDT | 18% | 17% | 0% | 25% |  |
| ETHUSDT | 17% | 17% | 0% | 28% |  |
| UNIUSDT | 17% | 17% | 0% | 26% |  |
| BTCUSDT | 16% | 17% | 0% | 28% |  |
