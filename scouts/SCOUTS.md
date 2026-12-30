# UpScout / DownScout (hourly candles, 24-hour horizon) — forward record

Updated 2026-12-30 16:01 UTC. Predictions so far: 8209; scored (horizon passed): 7488. Current models trained to 2026-12-01; historical rows may use earlier models. Every prediction is written before its outcome is known. Information only: no bot trades these.

| Scout | forward AUC | flagged calls | hit rate when flagged | base rate | paper P&L of flags after costs |
|---|---|---|---|---|---|
| UpScout | 0.566 | 61 | 13.1% | 6.9% | -1 bp/trade |
| DownScout | 0.668 | 94 | 9.6% | 16.5% | -136 bp/trade |

Skill is real only if forward AUC stays above 0.55 and flagged hit rates stay above the base rate over hundreds of scored calls (history: UpScout AUC 0.61, DownScout 0.57 in 2025–26).

## What it said, and what came

| Scout | it said | it came | scored |
|---|---|---|---|
| UpScout | up to 10% | 2.7% | 1879 |
| UpScout | 10% to 20% | 8.5% | 4627 |
| UpScout | 20% to 30% | 7.2% | 947 |
| DownScout | up to 10% | 7.8% | 2352 |
| DownScout | 10% to 20% | 19.3% | 4485 |
| DownScout | 20% to 30% | 31.7% | 583 |

## Latest call (2026-12-30T15:00 UTC)

| coin | says up move 24h | says down move 24h | says trend turns up | says trend turns down | flags |
|---|---|---|---|---|---|
| DOGEUSDT | 33% | 17% | 0% | 29% | UP |
| ETCUSDT | 29% | 17% | 0% | 28% | UP |
| ARBUSDT | 25% | 16% | 0% | 28% |  |
| LTCUSDT | 24% | 17% | 0% | 28% |  |
| LINKUSDT | 24% | 17% | 0% | 27% |  |
| APTUSDT | 23% | 17% | 0% | 27% |  |
| TRXUSDT | 22% | 21% | 0% | 32% |  |
| OPUSDT | 21% | 17% | 0% | 29% |  |
| UNIUSDT | 21% | 18% | 0% | 28% |  |
| ATOMUSDT | 21% | 17% | 0% | 29% |  |
| XLMUSDT | 21% | 17% | 0% | 27% |  |
| ADAUSDT | 21% | 17% | 0% | 26% |  |
| SUIUSDT | 21% | 17% | 0% | 28% |  |
| AVAXUSDT | 21% | 17% | 0% | 27% |  |
| XRPUSDT | 21% | 17% | 0% | 34% |  |
| SEIUSDT | 20% | 16% | 0% | 27% |  |
| DOTUSDT | 19% | 16% | 0% | 25% |  |
| 1000PEPEUSDT | 19% | 17% | 0% | 30% |  |
| NEARUSDT | 19% | 16% | 0% | 28% |  |
| BCHUSDT | 18% | 16% | 0% | 28% |  |
| AAVEUSDT | 18% | 16% | 0% | 28% |  |
| INJUSDT | 18% | 17% | 0% | 29% |  |
| TIAUSDT | 17% | 16% | 0% | 28% |  |
| FILUSDT | 17% | 16% | 0% | 31% |  |
| BNBUSDT | 16% | 18% | 0% | 28% |  |
| WIFUSDT | 16% | 17% | 0% | 29% |  |
| SOLUSDT | 16% | 18% | 0% | 32% |  |
| HBARUSDT | 16% | 18% | 0% | 28% |  |
| ETHUSDT | 14% | 18% | 0% | 32% |  |
| BTCUSDT | 14% | 18% | 0% | 32% |  |
