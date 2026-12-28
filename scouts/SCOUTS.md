# UpScout / DownScout (hourly candles, 24-hour horizon) — forward record

Updated 2026-12-28 02:01 UTC. Predictions so far: 6349; scored (horizon passed): 5628. Current models trained to 2026-12-01; historical rows may use earlier models. Every prediction is written before its outcome is known. Information only: no bot trades these.

| Scout | forward AUC | flagged calls | hit rate when flagged | base rate | paper P&L of flags after costs |
|---|---|---|---|---|---|
| UpScout | 0.604 | 53 | 15.1% | 6.8% | +3 bp/trade |
| DownScout | 0.650 | 92 | 7.6% | 14.1% | -148 bp/trade |

Skill is real only if forward AUC stays above 0.55 and flagged hit rates stay above the base rate over hundreds of scored calls (history: UpScout AUC 0.61, DownScout 0.57 in 2025–26).

## What it said, and what came

| Scout | it said | it came | scored |
|---|---|---|---|
| UpScout | up to 10% | 2.8% | 1799 |
| UpScout | 10% to 20% | 8.7% | 3150 |
| UpScout | 20% to 30% | 8.5% | 646 |
| DownScout | up to 10% | 7.8% | 2346 |
| DownScout | 10% to 20% | 17.8% | 2752 |
| DownScout | 20% to 30% | 26.0% | 462 |

## Latest call (2026-12-28T01:00 UTC)

| coin | says up move 24h | says down move 24h | says trend turns up | says trend turns down | flags |
|---|---|---|---|---|---|
| DOTUSDT | 24% | 19% | 29% | 0% |  |
| ADAUSDT | 24% | 17% | 33% | 0% |  |
| XLMUSDT | 23% | 25% | 31% | 0% |  |
| ATOMUSDT | 23% | 21% | 31% | 0% |  |
| 1000PEPEUSDT | 23% | 19% | 32% | 0% |  |
| SEIUSDT | 21% | 16% | 31% | 0% |  |
| APTUSDT | 21% | 19% | 31% | 0% |  |
| AVAXUSDT | 20% | 19% | 30% | 0% |  |
| HBARUSDT | 20% | 17% | 31% | 0% |  |
| DOGEUSDT | 19% | 18% | 31% | 0% |  |
| FILUSDT | 18% | 19% | 27% | 0% |  |
| SUIUSDT | 18% | 22% | 26% | 0% |  |
| LINKUSDT | 18% | 21% | 29% | 0% |  |
| ARBUSDT | 17% | 17% | 26% | 0% |  |
| XRPUSDT | 17% | 18% | 26% | 0% |  |
| ETCUSDT | 17% | 24% | 25% | 0% |  |
| UNIUSDT | 17% | 19% | 28% | 0% |  |
| OPUSDT | 16% | 21% | 26% | 0% |  |
| LTCUSDT | 16% | 17% | 26% | 0% |  |
| NEARUSDT | 16% | 16% | 23% | 0% |  |
| TRXUSDT | 16% | 26% | 26% | 0% |  |
| SOLUSDT | 16% | 18% | 26% | 0% |  |
| AAVEUSDT | 16% | 20% | 21% | 0% |  |
| ETHUSDT | 16% | 20% | 21% | 0% |  |
| BTCUSDT | 16% | 21% | 21% | 0% |  |
| WIFUSDT | 15% | 25% | 25% | 0% |  |
| BCHUSDT | 15% | 19% | 21% | 0% |  |
| BNBUSDT | 15% | 21% | 22% | 0% |  |
| TIAUSDT | 15% | 22% | 24% | 0% |  |
| INJUSDT | 14% | 20% | 21% | 0% |  |
