# UpScout / DownScout (hourly candles, 24-hour horizon) — forward record

Updated 2026-12-27 02:01 UTC. Predictions so far: 5629; scored (horizon passed): 4908. Current models trained to 2026-12-01; historical rows may use earlier models. Every prediction is written before its outcome is known. Information only: no bot trades these.

| Scout | forward AUC | flagged calls | hit rate when flagged | base rate | paper P&L of flags after costs |
|---|---|---|---|---|---|
| UpScout | 0.569 | 53 | 15.1% | 7.7% | +3 bp/trade |
| DownScout | 0.627 | 92 | 7.6% | 16.1% | -148 bp/trade |

Skill is real only if forward AUC stays above 0.55 and flagged hit rates stay above the base rate over hundreds of scored calls (history: UpScout AUC 0.61, DownScout 0.57 in 2025–26).

## Latest call (2026-12-27T01:00 UTC)

| coin | P(up move 24h) | P(down move 24h) | P(trend turns up) | P(trend turns down) | flags |
|---|---|---|---|---|---|
| XRPUSDT | 16% | 14% | 26% | 0% |  |
| UNIUSDT | 16% | 14% | 0% | 37% |  |
| AAVEUSDT | 15% | 13% | 0% | 30% |  |
| LINKUSDT | 15% | 15% | 19% | 0% |  |
| TRXUSDT | 14% | 14% | 0% | 28% |  |
| LTCUSDT | 14% | 18% | 0% | 34% |  |
| BTCUSDT | 14% | 16% | 0% | 27% |  |
| HBARUSDT | 14% | 14% | 17% | 0% |  |
| BNBUSDT | 13% | 15% | 0% | 24% |  |
| INJUSDT | 13% | 13% | 0% | 29% |  |
| BCHUSDT | 12% | 15% | 19% | 0% |  |
| ETHUSDT | 12% | 12% | 0% | 25% |  |
| XLMUSDT | 12% | 20% | 16% | 0% |  |
| SOLUSDT | 10% | 14% | 19% | 0% |  |
| NEARUSDT | 10% | 12% | 0% | 27% |  |
| TIAUSDT | 10% | 11% | 20% | 0% |  |
| OPUSDT | 10% | 15% | 17% | 0% |  |
| ETCUSDT | 10% | 15% | 0% | 32% |  |
| 1000PEPEUSDT | 10% | 16% | 21% | 0% |  |
| SUIUSDT | 9% | 17% | 22% | 0% |  |
| APTUSDT | 9% | 18% | 0% | 39% | TURN↓ |
| ADAUSDT | 9% | 14% | 18% | 0% |  |
| WIFUSDT | 9% | 15% | 18% | 0% |  |
| DOGEUSDT | 9% | 15% | 18% | 0% |  |
| SEIUSDT | 8% | 14% | 19% | 0% |  |
| AVAXUSDT | 8% | 15% | 0% | 35% |  |
| DOTUSDT | 8% | 17% | 0% | 36% |  |
| FILUSDT | 7% | 14% | 14% | 0% |  |
| ATOMUSDT | 7% | 14% | 17% | 0% |  |
| ARBUSDT | 6% | 15% | 16% | 0% |  |
