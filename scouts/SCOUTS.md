# UpScout / DownScout (hourly candles, 24-hour horizon) — forward record

Updated 2026-12-30 10:01 UTC. Predictions so far: 8029; scored (horizon passed): 7308. Current models trained to 2026-12-01; historical rows may use earlier models. Every prediction is written before its outcome is known. Information only: no bot trades these.

| Scout | forward AUC | flagged calls | hit rate when flagged | base rate | paper P&L of flags after costs |
|---|---|---|---|---|---|
| UpScout | 0.565 | 60 | 13.3% | 6.6% | -3 bp/trade |
| DownScout | 0.671 | 94 | 9.6% | 16.9% | -136 bp/trade |

Skill is real only if forward AUC stays above 0.55 and flagged hit rates stay above the base rate over hundreds of scored calls (history: UpScout AUC 0.61, DownScout 0.57 in 2025–26).

## What it said, and what came

| Scout | it said | it came | scored |
|---|---|---|---|
| UpScout | up to 10% | 2.7% | 1879 |
| UpScout | 10% to 20% | 8.1% | 4486 |
| UpScout | 20% to 30% | 7.3% | 908 |
| DownScout | up to 10% | 7.8% | 2352 |
| DownScout | 10% to 20% | 20.1% | 4305 |
| DownScout | 20% to 30% | 31.7% | 583 |

## Latest call (2026-12-30T09:00 UTC)

| coin | says up move 24h | says down move 24h | says trend turns up | says trend turns down | flags |
|---|---|---|---|---|---|
| DOGEUSDT | 37% | 17% | 0% | 23% | UP |
| ETCUSDT | 34% | 18% | 0% | 22% | UP |
| APTUSDT | 29% | 17% | 0% | 25% | UP |
| LINKUSDT | 28% | 19% | 0% | 25% |  |
| ADAUSDT | 27% | 16% | 0% | 24% |  |
| LTCUSDT | 27% | 17% | 31% | 0% |  |
| ARBUSDT | 26% | 17% | 0% | 25% |  |
| SEIUSDT | 25% | 16% | 0% | 24% |  |
| SUIUSDT | 25% | 17% | 0% | 24% |  |
| TRXUSDT | 23% | 18% | 32% | 0% |  |
| TIAUSDT | 23% | 18% | 0% | 28% |  |
| AVAXUSDT | 23% | 17% | 0% | 24% |  |
| ATOMUSDT | 22% | 17% | 0% | 25% |  |
| INJUSDT | 22% | 16% | 0% | 28% |  |
| DOTUSDT | 22% | 17% | 0% | 26% |  |
| XRPUSDT | 22% | 16% | 0% | 23% |  |
| 1000PEPEUSDT | 22% | 16% | 0% | 28% |  |
| FILUSDT | 21% | 15% | 0% | 27% |  |
| NEARUSDT | 21% | 19% | 0% | 27% |  |
| SOLUSDT | 21% | 19% | 0% | 28% |  |
| XLMUSDT | 21% | 18% | 0% | 24% |  |
| OPUSDT | 21% | 17% | 0% | 26% |  |
| WIFUSDT | 20% | 18% | 0% | 28% |  |
| AAVEUSDT | 20% | 15% | 28% | 0% |  |
| BCHUSDT | 19% | 18% | 0% | 27% |  |
| HBARUSDT | 18% | 16% | 29% | 0% |  |
| UNIUSDT | 17% | 17% | 0% | 26% |  |
| ETHUSDT | 17% | 18% | 0% | 28% |  |
| BNBUSDT | 17% | 18% | 0% | 23% |  |
| BTCUSDT | 16% | 18% | 0% | 29% |  |
