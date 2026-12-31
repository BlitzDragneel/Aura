# UpScout / DownScout (hourly candles, 24-hour horizon) — forward record

Updated 2026-12-31 00:01 UTC. Predictions so far: 8449; scored (horizon passed): 7728. Current models trained to 2026-12-01; historical rows may use earlier models. Every prediction is written before its outcome is known. Information only: no bot trades these.

| Scout | forward AUC | flagged calls | hit rate when flagged | base rate | paper P&L of flags after costs |
|---|---|---|---|---|---|
| UpScout | 0.566 | 61 | 13.1% | 7.2% | -1 bp/trade |
| DownScout | 0.665 | 94 | 9.6% | 16.0% | -136 bp/trade |

Skill is real only if forward AUC stays above 0.55 and flagged hit rates stay above the base rate over hundreds of scored calls (history: UpScout AUC 0.61, DownScout 0.57 in 2025–26).

## What it said, and what came

| Scout | it said | it came | scored |
|---|---|---|---|
| UpScout | up to 10% | 2.7% | 1879 |
| UpScout | 10% to 20% | 8.9% | 4827 |
| UpScout | 20% to 30% | 7.2% | 987 |
| DownScout | up to 10% | 7.8% | 2352 |
| DownScout | 10% to 20% | 18.4% | 4719 |
| DownScout | 20% to 30% | 31.4% | 589 |

## Latest call (2026-12-30T23:00 UTC)

| coin | says up move 24h | says down move 24h | says trend turns up | says trend turns down | flags |
|---|---|---|---|---|---|
| DOGEUSDT | 27% | 17% | 28% | 0% |  |
| LTCUSDT | 24% | 18% | 26% | 0% |  |
| 1000PEPEUSDT | 24% | 21% | 0% | 32% |  |
| APTUSDT | 23% | 17% | 34% | 0% |  |
| XLMUSDT | 23% | 19% | 35% | 0% |  |
| ETCUSDT | 23% | 16% | 26% | 0% |  |
| LINKUSDT | 22% | 18% | 26% | 0% |  |
| SUIUSDT | 21% | 17% | 31% | 0% |  |
| TRXUSDT | 21% | 18% | 0% | 36% |  |
| OPUSDT | 21% | 19% | 0% | 34% |  |
| NEARUSDT | 21% | 18% | 0% | 30% |  |
| AAVEUSDT | 21% | 19% | 0% | 32% |  |
| XRPUSDT | 20% | 16% | 32% | 0% |  |
| ARBUSDT | 19% | 15% | 25% | 0% |  |
| ATOMUSDT | 19% | 18% | 22% | 0% |  |
| BNBUSDT | 19% | 19% | 22% | 0% |  |
| AVAXUSDT | 19% | 15% | 27% | 0% |  |
| ADAUSDT | 18% | 17% | 24% | 0% |  |
| DOTUSDT | 18% | 17% | 27% | 0% |  |
| INJUSDT | 18% | 17% | 29% | 0% |  |
| UNIUSDT | 18% | 17% | 0% | 32% |  |
| HBARUSDT | 17% | 16% | 28% | 0% |  |
| BTCUSDT | 17% | 20% | 0% | 34% |  |
| BCHUSDT | 17% | 17% | 28% | 0% |  |
| SOLUSDT | 17% | 18% | 28% | 0% |  |
| TIAUSDT | 17% | 18% | 24% | 0% |  |
| SEIUSDT | 17% | 16% | 27% | 0% |  |
| FILUSDT | 16% | 18% | 23% | 0% |  |
| WIFUSDT | 15% | 19% | 24% | 0% |  |
| ETHUSDT | 15% | 21% | 28% | 0% |  |
