# UpScout / DownScout (hourly candles, 24-hour horizon) — forward record

Updated 2026-12-30 15:01 UTC. Predictions so far: 8179; scored (horizon passed): 7458. Current models trained to 2026-12-01; historical rows may use earlier models. Every prediction is written before its outcome is known. Information only: no bot trades these.

| Scout | forward AUC | flagged calls | hit rate when flagged | base rate | paper P&L of flags after costs |
|---|---|---|---|---|---|
| UpScout | 0.566 | 61 | 13.1% | 6.9% | -1 bp/trade |
| DownScout | 0.669 | 94 | 9.6% | 16.6% | -136 bp/trade |

Skill is real only if forward AUC stays above 0.55 and flagged hit rates stay above the base rate over hundreds of scored calls (history: UpScout AUC 0.61, DownScout 0.57 in 2025–26).

## What it said, and what came

| Scout | it said | it came | scored |
|---|---|---|---|
| UpScout | up to 10% | 2.7% | 1879 |
| UpScout | 10% to 20% | 8.4% | 4602 |
| UpScout | 20% to 30% | 7.2% | 942 |
| DownScout | up to 10% | 7.8% | 2352 |
| DownScout | 10% to 20% | 19.4% | 4455 |
| DownScout | 20% to 30% | 31.7% | 583 |

## Latest call (2026-12-30T14:00 UTC)

| coin | says up move 24h | says down move 24h | says trend turns up | says trend turns down | flags |
|---|---|---|---|---|---|
| DOGEUSDT | 28% | 19% | 0% | 29% |  |
| OPUSDT | 25% | 20% | 0% | 29% |  |
| ETCUSDT | 25% | 19% | 0% | 30% |  |
| ARBUSDT | 23% | 17% | 0% | 31% |  |
| TRXUSDT | 23% | 22% | 34% | 0% |  |
| NEARUSDT | 22% | 18% | 0% | 29% |  |
| ATOMUSDT | 22% | 18% | 0% | 32% |  |
| LTCUSDT | 22% | 19% | 0% | 31% |  |
| LINKUSDT | 22% | 18% | 0% | 29% |  |
| BCHUSDT | 22% | 17% | 0% | 31% |  |
| APTUSDT | 21% | 18% | 0% | 30% |  |
| 1000PEPEUSDT | 21% | 18% | 0% | 33% |  |
| ADAUSDT | 21% | 18% | 0% | 31% |  |
| SEIUSDT | 21% | 17% | 0% | 31% |  |
| UNIUSDT | 21% | 20% | 0% | 31% |  |
| AVAXUSDT | 20% | 18% | 0% | 29% |  |
| SUIUSDT | 20% | 18% | 0% | 30% |  |
| XLMUSDT | 20% | 18% | 0% | 29% |  |
| AAVEUSDT | 20% | 19% | 0% | 30% |  |
| XRPUSDT | 19% | 17% | 0% | 31% |  |
| DOTUSDT | 19% | 16% | 0% | 26% |  |
| TIAUSDT | 18% | 17% | 0% | 28% |  |
| INJUSDT | 18% | 17% | 0% | 31% |  |
| BNBUSDT | 17% | 19% | 0% | 31% |  |
| FILUSDT | 17% | 17% | 0% | 32% |  |
| WIFUSDT | 17% | 19% | 0% | 30% |  |
| HBARUSDT | 17% | 19% | 0% | 30% |  |
| SOLUSDT | 17% | 19% | 0% | 35% |  |
| ETHUSDT | 16% | 18% | 0% | 32% |  |
| BTCUSDT | 15% | 20% | 0% | 35% |  |
