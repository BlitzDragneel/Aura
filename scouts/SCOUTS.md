# UpScout / DownScout (hourly candles, 24-hour horizon) — forward record

Updated 2026-12-27 22:01 UTC. Predictions so far: 6229; scored (horizon passed): 5508. Current models trained to 2026-12-01; historical rows may use earlier models. Every prediction is written before its outcome is known. Information only: no bot trades these.

| Scout | forward AUC | flagged calls | hit rate when flagged | base rate | paper P&L of flags after costs |
|---|---|---|---|---|---|
| UpScout | 0.599 | 53 | 15.1% | 7.0% | +3 bp/trade |
| DownScout | 0.650 | 92 | 7.6% | 14.5% | -148 bp/trade |

Skill is real only if forward AUC stays above 0.55 and flagged hit rates stay above the base rate over hundreds of scored calls (history: UpScout AUC 0.61, DownScout 0.57 in 2025–26).

## What it said, and what came

| Scout | it said | it came | scored |
|---|---|---|---|
| UpScout | up to 10% | 3.0% | 1723 |
| UpScout | 10% to 20% | 8.8% | 3106 |
| UpScout | 20% to 30% | 8.5% | 646 |
| DownScout | up to 10% | 8.0% | 2293 |
| DownScout | 10% to 20% | 18.2% | 2685 |
| DownScout | 20% to 30% | 26.0% | 462 |

## Latest call (2026-12-27T21:00 UTC)

| coin | says up move 24h | says down move 24h | says trend turns up | says trend turns down | flags |
|---|---|---|---|---|---|
| BTCUSDT | 27% | 14% | 0% | 30% |  |
| BNBUSDT | 26% | 13% | 0% | 29% |  |
| TRXUSDT | 26% | 16% | 0% | 26% |  |
| ETHUSDT | 25% | 12% | 0% | 30% |  |
| AAVEUSDT | 23% | 13% | 0% | 34% |  |
| BCHUSDT | 22% | 12% | 0% | 30% |  |
| UNIUSDT | 22% | 12% | 0% | 26% |  |
| LINKUSDT | 22% | 17% | 0% | 33% |  |
| XRPUSDT | 21% | 13% | 27% | 0% |  |
| OPUSDT | 20% | 17% | 28% | 0% |  |
| XLMUSDT | 20% | 23% | 36% | 0% |  |
| INJUSDT | 20% | 14% | 25% | 0% |  |
| ADAUSDT | 20% | 14% | 32% | 0% |  |
| LTCUSDT | 19% | 12% | 0% | 28% |  |
| HBARUSDT | 19% | 12% | 0% | 27% |  |
| 1000PEPEUSDT | 19% | 14% | 0% | 28% |  |
| SOLUSDT | 18% | 13% | 0% | 31% |  |
| DOTUSDT | 18% | 16% | 26% | 0% |  |
| DOGEUSDT | 18% | 14% | 0% | 29% |  |
| ATOMUSDT | 17% | 17% | 29% | 0% |  |
| SEIUSDT | 17% | 13% | 30% | 0% |  |
| APTUSDT | 17% | 15% | 29% | 0% |  |
| FILUSDT | 16% | 14% | 31% | 0% |  |
| SUIUSDT | 16% | 16% | 0% | 32% |  |
| TIAUSDT | 16% | 15% | 28% | 0% |  |
| AVAXUSDT | 16% | 16% | 0% | 32% |  |
| ETCUSDT | 16% | 18% | 0% | 40% | TURN↓ |
| NEARUSDT | 15% | 14% | 23% | 0% |  |
| ARBUSDT | 15% | 15% | 30% | 0% |  |
| WIFUSDT | 14% | 16% | 0% | 34% |  |
