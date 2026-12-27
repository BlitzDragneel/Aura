# UpScout / DownScout (hourly candles, 24-hour horizon) — forward record

Updated 2026-12-27 03:01 UTC. Predictions so far: 5659; scored (horizon passed): 4938. Current models trained to 2026-12-01; historical rows may use earlier models. Every prediction is written before its outcome is known. Information only: no bot trades these.

| Scout | forward AUC | flagged calls | hit rate when flagged | base rate | paper P&L of flags after costs |
|---|---|---|---|---|---|
| UpScout | 0.570 | 53 | 15.1% | 7.6% | +3 bp/trade |
| DownScout | 0.626 | 92 | 7.6% | 16.1% | -148 bp/trade |

Skill is real only if forward AUC stays above 0.55 and flagged hit rates stay above the base rate over hundreds of scored calls (history: UpScout AUC 0.61, DownScout 0.57 in 2025–26).

## Latest call (2026-12-27T02:00 UTC)

| coin | P(up move 24h) | P(down move 24h) | P(trend turns up) | P(trend turns down) | flags |
|---|---|---|---|---|---|
| TRXUSDT | 18% | 16% | 0% | 34% |  |
| BTCUSDT | 17% | 17% | 0% | 33% |  |
| XRPUSDT | 16% | 14% | 22% | 0% |  |
| BCHUSDT | 15% | 14% | 18% | 0% |  |
| BNBUSDT | 15% | 16% | 0% | 31% |  |
| AAVEUSDT | 14% | 14% | 0% | 33% |  |
| UNIUSDT | 14% | 15% | 0% | 40% | TURN↓ |
| ETHUSDT | 14% | 14% | 0% | 35% |  |
| LINKUSDT | 13% | 15% | 19% | 0% |  |
| XLMUSDT | 13% | 18% | 19% | 0% |  |
| 1000PEPEUSDT | 13% | 19% | 25% | 0% |  |
| SOLUSDT | 13% | 14% | 20% | 0% |  |
| INJUSDT | 13% | 12% | 0% | 35% |  |
| HBARUSDT | 12% | 12% | 23% | 0% |  |
| LTCUSDT | 12% | 19% | 15% | 0% |  |
| NEARUSDT | 11% | 12% | 0% | 32% |  |
| APTUSDT | 11% | 18% | 22% | 0% |  |
| OPUSDT | 10% | 16% | 20% | 0% |  |
| ATOMUSDT | 10% | 17% | 22% | 0% |  |
| TIAUSDT | 10% | 12% | 21% | 0% |  |
| ETCUSDT | 10% | 16% | 22% | 0% |  |
| DOGEUSDT | 10% | 16% | 22% | 0% |  |
| AVAXUSDT | 10% | 19% | 0% | 38% |  |
| SEIUSDT | 9% | 17% | 22% | 0% |  |
| SUIUSDT | 9% | 21% | 21% | 0% |  |
| ADAUSDT | 9% | 15% | 22% | 0% |  |
| DOTUSDT | 9% | 20% | 20% | 0% |  |
| WIFUSDT | 8% | 19% | 20% | 0% |  |
| FILUSDT | 7% | 15% | 16% | 0% |  |
| ARBUSDT | 7% | 15% | 18% | 0% |  |
