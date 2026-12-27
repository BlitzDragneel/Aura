# UpScout / DownScout (hourly candles, 24-hour horizon) — forward record

Updated 2026-12-27 21:08 UTC. Predictions so far: 6199; scored (horizon passed): 5478. Current models trained to 2026-12-01; historical rows may use earlier models. Every prediction is written before its outcome is known. Information only: no bot trades these.

| Scout | forward AUC | flagged calls | hit rate when flagged | base rate | paper P&L of flags after costs |
|---|---|---|---|---|---|
| UpScout | 0.597 | 53 | 15.1% | 7.0% | +3 bp/trade |
| DownScout | 0.648 | 92 | 7.6% | 14.5% | -148 bp/trade |

Skill is real only if forward AUC stays above 0.55 and flagged hit rates stay above the base rate over hundreds of scored calls (history: UpScout AUC 0.61, DownScout 0.57 in 2025–26).

## What it said, and what came

| Scout | it said | it came | scored |
|---|---|---|---|
| UpScout | up to 10% | 3.0% | 1695 |
| UpScout | 10% to 20% | 8.8% | 3104 |
| UpScout | 20% to 30% | 8.5% | 646 |
| DownScout | up to 10% | 8.1% | 2264 |
| DownScout | 10% to 20% | 18.3% | 2684 |
| DownScout | 20% to 30% | 26.0% | 462 |

## Latest call (2026-12-27T20:00 UTC)

| coin | says up move 24h | says down move 24h | says trend turns up | says trend turns down | flags |
|---|---|---|---|---|---|
| BNBUSDT | 26% | 16% | 0% | 34% |  |
| BTCUSDT | 26% | 17% | 0% | 32% |  |
| ETHUSDT | 24% | 15% | 0% | 32% |  |
| TRXUSDT | 24% | 16% | 0% | 26% |  |
| UNIUSDT | 20% | 13% | 0% | 28% |  |
| BCHUSDT | 20% | 14% | 0% | 32% |  |
| LTCUSDT | 19% | 13% | 0% | 29% |  |
| AAVEUSDT | 19% | 15% | 0% | 31% |  |
| XLMUSDT | 19% | 23% | 33% | 0% |  |
| LINKUSDT | 19% | 17% | 0% | 33% |  |
| XRPUSDT | 18% | 15% | 23% | 0% |  |
| ADAUSDT | 18% | 14% | 30% | 0% |  |
| OPUSDT | 17% | 18% | 26% | 0% |  |
| SOLUSDT | 17% | 14% | 0% | 30% |  |
| FILUSDT | 17% | 15% | 0% | 30% |  |
| HBARUSDT | 16% | 13% | 0% | 27% |  |
| 1000PEPEUSDT | 15% | 16% | 0% | 30% |  |
| APTUSDT | 15% | 19% | 0% | 28% |  |
| DOTUSDT | 15% | 17% | 23% | 0% |  |
| INJUSDT | 15% | 15% | 22% | 0% |  |
| SEIUSDT | 15% | 13% | 26% | 0% |  |
| AVAXUSDT | 14% | 16% | 0% | 30% |  |
| ATOMUSDT | 14% | 18% | 0% | 30% |  |
| TIAUSDT | 14% | 16% | 0% | 28% |  |
| DOGEUSDT | 14% | 15% | 0% | 25% |  |
| ETCUSDT | 14% | 22% | 0% | 40% | TURN↓ |
| ARBUSDT | 13% | 14% | 26% | 0% |  |
| NEARUSDT | 13% | 14% | 20% | 0% |  |
| SUIUSDT | 13% | 16% | 0% | 32% |  |
| WIFUSDT | 12% | 18% | 0% | 36% |  |
