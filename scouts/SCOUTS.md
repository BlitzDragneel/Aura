# UpScout / DownScout (hourly candles, 24-hour horizon) — forward record

Updated 2026-12-30 18:01 UTC. Predictions so far: 8269; scored (horizon passed): 7548. Current models trained to 2026-12-01; historical rows may use earlier models. Every prediction is written before its outcome is known. Information only: no bot trades these.

| Scout | forward AUC | flagged calls | hit rate when flagged | base rate | paper P&L of flags after costs |
|---|---|---|---|---|---|
| UpScout | 0.567 | 61 | 13.1% | 6.9% | -1 bp/trade |
| DownScout | 0.667 | 94 | 9.6% | 16.4% | -136 bp/trade |

Skill is real only if forward AUC stays above 0.55 and flagged hit rates stay above the base rate over hundreds of scored calls (history: UpScout AUC 0.61, DownScout 0.57 in 2025–26).

## What it said, and what came

| Scout | it said | it came | scored |
|---|---|---|---|
| UpScout | up to 10% | 2.7% | 1879 |
| UpScout | 10% to 20% | 8.5% | 4675 |
| UpScout | 20% to 30% | 7.2% | 959 |
| DownScout | up to 10% | 7.8% | 2352 |
| DownScout | 10% to 20% | 19.1% | 4545 |
| DownScout | 20% to 30% | 31.7% | 583 |

## Latest call (2026-12-30T17:00 UTC)

| coin | says up move 24h | says down move 24h | says trend turns up | says trend turns down | flags |
|---|---|---|---|---|---|
| ETCUSDT | 36% | 18% | 0% | 29% | UP |
| DOGEUSDT | 33% | 17% | 0% | 28% | UP |
| APTUSDT | 32% | 18% | 0% | 30% | UP |
| LINKUSDT | 30% | 16% | 0% | 27% | UP |
| SUIUSDT | 28% | 18% | 0% | 30% |  |
| SEIUSDT | 26% | 18% | 0% | 27% |  |
| AVAXUSDT | 25% | 19% | 0% | 33% |  |
| ADAUSDT | 24% | 17% | 0% | 27% |  |
| 1000PEPEUSDT | 24% | 16% | 0% | 26% |  |
| ATOMUSDT | 24% | 17% | 0% | 28% |  |
| ARBUSDT | 23% | 18% | 0% | 33% |  |
| XLMUSDT | 23% | 20% | 27% | 0% |  |
| HBARUSDT | 22% | 19% | 0% | 24% |  |
| TRXUSDT | 21% | 17% | 0% | 31% |  |
| DOTUSDT | 20% | 17% | 0% | 27% |  |
| SOLUSDT | 20% | 18% | 0% | 27% |  |
| BCHUSDT | 20% | 16% | 0% | 28% |  |
| LTCUSDT | 20% | 19% | 0% | 27% |  |
| AAVEUSDT | 19% | 16% | 0% | 26% |  |
| FILUSDT | 19% | 17% | 0% | 31% |  |
| XRPUSDT | 18% | 18% | 0% | 26% |  |
| INJUSDT | 18% | 15% | 0% | 29% |  |
| OPUSDT | 17% | 17% | 0% | 29% |  |
| BNBUSDT | 17% | 18% | 0% | 28% |  |
| TIAUSDT | 17% | 15% | 0% | 31% |  |
| UNIUSDT | 17% | 17% | 0% | 31% |  |
| NEARUSDT | 16% | 16% | 0% | 28% |  |
| ETHUSDT | 15% | 17% | 0% | 31% |  |
| BTCUSDT | 15% | 18% | 0% | 29% |  |
| WIFUSDT | 15% | 16% | 0% | 21% |  |
