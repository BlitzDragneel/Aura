# Fast scouts (15-minute candles, 4-hour horizon) — forward record

Updated 2026-12-19 22:36 UTC. Predictions so far: 3538; scored (horizon passed): 3480. Models trained to 2026-11-03. Every prediction is written before its outcome is known. Information only: no bot trades these.

| Scout | forward AUC | flagged calls | hit rate when flagged | base rate | paper P&L of flags after costs |
|---|---|---|---|---|---|
| UpScout | 0.674 | 59 | 64.4% | 13.2% | +210 bp/trade |
| DownScout | 0.617 | 69 | 18.8% | 15.1% | -108 bp/trade |

Skill is real only if forward AUC stays above 0.55 and flagged hit rates stay above the base rate over hundreds of scored calls (history: UpScout AUC 0.61, DownScout 0.57 in 2025–26).

## Latest call (2026-12-19T22:15 UTC)

| coin | P(up move 4h) | P(down move 4h) | P(trend turns up) | P(trend turns down) | flags |
|---|---|---|---|---|---|
| INJUSDT | 18% | 14% | 0% | 36% |  |
| OPUSDT | 14% | 10% | 0% | 23% |  |
| LTCUSDT | 12% | 12% | 0% | 35% |  |
| XLMUSDT | 11% | 9% | 0% | 25% |  |
| NEARUSDT | 10% | 12% | 0% | 35% |  |
| UNIUSDT | 10% | 14% | 0% | 39% | TURN↓ |
| SEIUSDT | 9% | 12% | 0% | 35% |  |
| SUIUSDT | 9% | 13% | 0% | 38% | TURN↓ |
| TIAUSDT | 9% | 11% | 0% | 35% |  |
| TRXUSDT | 8% | 9% | 22% | 0% |  |
| DOGEUSDT | 8% | 13% | 0% | 38% |  |
| DOTUSDT | 8% | 11% | 0% | 33% |  |
| FILUSDT | 8% | 9% | 20% | 0% |  |
| ETCUSDT | 8% | 12% | 0% | 32% |  |
| ARBUSDT | 8% | 10% | 0% | 30% |  |
| AVAXUSDT | 8% | 10% | 0% | 31% |  |
| ATOMUSDT | 8% | 11% | 0% | 33% |  |
| BNBUSDT | 8% | 10% | 0% | 32% |  |
| HBARUSDT | 8% | 10% | 0% | 32% |  |
| ETHUSDT | 8% | 11% | 0% | 33% |  |
| ADAUSDT | 7% | 11% | 0% | 32% |  |
| SOLUSDT | 7% | 12% | 0% | 34% |  |
| BTCUSDT | 7% | 10% | 0% | 28% |  |
| BCHUSDT | 7% | 8% | 0% | 25% |  |
| XRPUSDT | 7% | 9% | 0% | 31% |  |
| APTUSDT | 7% | 8% | 0% | 30% |  |
| WIFUSDT | 6% | 8% | 0% | 27% |  |
| AAVEUSDT | 6% | 10% | 0% | 26% |  |
| LINKUSDT | 6% | 10% | 0% | 28% |  |
