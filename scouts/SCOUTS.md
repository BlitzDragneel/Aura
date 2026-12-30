# UpScout / DownScout (hourly candles, 24-hour horizon) — forward record

Updated 2026-12-30 02:01 UTC. Predictions so far: 7789; scored (horizon passed): 7068. Current models trained to 2026-12-01; historical rows may use earlier models. Every prediction is written before its outcome is known. Information only: no bot trades these.

| Scout | forward AUC | flagged calls | hit rate when flagged | base rate | paper P&L of flags after costs |
|---|---|---|---|---|---|
| UpScout | 0.572 | 53 | 15.1% | 6.6% | +3 bp/trade |
| DownScout | 0.674 | 94 | 9.6% | 17.1% | -136 bp/trade |

Skill is real only if forward AUC stays above 0.55 and flagged hit rates stay above the base rate over hundreds of scored calls (history: UpScout AUC 0.61, DownScout 0.57 in 2025–26).

## What it said, and what came

| Scout | it said | it came | scored |
|---|---|---|---|
| UpScout | up to 10% | 2.7% | 1879 |
| UpScout | 10% to 20% | 8.0% | 4305 |
| UpScout | 20% to 30% | 7.8% | 851 |
| DownScout | up to 10% | 7.8% | 2352 |
| DownScout | 10% to 20% | 20.6% | 4068 |
| DownScout | 20% to 30% | 31.7% | 580 |

## Latest call (2026-12-30T01:00 UTC)

| coin | says up move 24h | says down move 24h | says trend turns up | says trend turns down | flags |
|---|---|---|---|---|---|
| DOGEUSDT | 27% | 17% | 35% | 0% |  |
| FILUSDT | 26% | 17% | 41% | 0% | TURN↑ |
| SUIUSDT | 23% | 18% | 34% | 0% |  |
| LINKUSDT | 23% | 16% | 35% | 0% |  |
| 1000PEPEUSDT | 23% | 16% | 0% | 26% |  |
| SEIUSDT | 22% | 17% | 34% | 0% |  |
| WIFUSDT | 22% | 19% | 0% | 30% |  |
| ETCUSDT | 22% | 17% | 32% | 0% |  |
| NEARUSDT | 21% | 20% | 0% | 30% |  |
| APTUSDT | 21% | 17% | 31% | 0% |  |
| INJUSDT | 21% | 17% | 32% | 0% |  |
| TRXUSDT | 20% | 18% | 36% | 0% |  |
| AVAXUSDT | 20% | 17% | 31% | 0% |  |
| SOLUSDT | 19% | 18% | 27% | 0% |  |
| ADAUSDT | 19% | 17% | 29% | 0% |  |
| LTCUSDT | 19% | 18% | 32% | 0% |  |
| ETHUSDT | 18% | 16% | 31% | 0% |  |
| TIAUSDT | 18% | 17% | 28% | 0% |  |
| UNIUSDT | 18% | 16% | 26% | 0% |  |
| HBARUSDT | 17% | 16% | 30% | 0% |  |
| ATOMUSDT | 17% | 18% | 26% | 0% |  |
| OPUSDT | 16% | 17% | 34% | 0% |  |
| XRPUSDT | 16% | 14% | 28% | 0% |  |
| XLMUSDT | 16% | 18% | 27% | 0% |  |
| ARBUSDT | 16% | 16% | 28% | 0% |  |
| BNBUSDT | 16% | 16% | 30% | 0% |  |
| AAVEUSDT | 16% | 16% | 27% | 0% |  |
| DOTUSDT | 15% | 20% | 0% | 29% |  |
| BCHUSDT | 15% | 15% | 26% | 0% |  |
| BTCUSDT | 13% | 17% | 27% | 0% |  |
