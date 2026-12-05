# Fast scouts (15-minute candles, 4-hour horizon) — forward record

Updated 2026-12-05 00:07 UTC. Predictions so far: 2407; scored (horizon passed): 2378. Models trained to 2026-11-03. Every prediction is written before its outcome is known. Information only: no bot trades these.

| Scout | forward AUC | flagged calls | hit rate when flagged | base rate | paper P&L of flags after costs |
|---|---|---|---|---|---|
| UpScout | 0.722 | 51 | 72.5% | 12.1% | +238 bp/trade |
| DownScout | 0.632 | 32 | 34.4% | 19.3% | -159 bp/trade |

Skill is real only if forward AUC stays above 0.55 and flagged hit rates stay above the base rate over hundreds of scored calls (history: UpScout AUC 0.61, DownScout 0.57 in 2025–26).

## Latest call (2026-12-04T23:45 UTC)

| coin | P(up move 4h) | P(down move 4h) | P(trend turns up) | P(trend turns down) | flags |
|---|---|---|---|---|---|
| TIAUSDT | 40% | 8% | 62% | 0% | UP TURN↑ |
| INJUSDT | 29% | 8% | 50% | 0% | UP TURN↑ |
| FILUSDT | 25% | 9% | 45% | 0% | UP TURN↑ |
| BNBUSDT | 22% | 10% | 42% | 0% | TURN↑ |
| DOTUSDT | 20% | 8% | 45% | 0% | TURN↑ |
| TRXUSDT | 19% | 13% | 34% | 0% |  |
| WIFUSDT | 18% | 5% | 46% | 0% | TURN↑ |
| ARBUSDT | 18% | 6% | 43% | 0% | TURN↑ |
| UNIUSDT | 18% | 8% | 39% | 0% | TURN↑ |
| LTCUSDT | 17% | 9% | 37% | 0% |  |
| AAVEUSDT | 17% | 9% | 41% | 0% | TURN↑ |
| BCHUSDT | 17% | 11% | 37% | 0% |  |
| ETCUSDT | 17% | 12% | 40% | 0% | TURN↑ |
| APTUSDT | 16% | 6% | 45% | 0% | TURN↑ |
| DOGEUSDT | 16% | 9% | 39% | 0% | TURN↑ |
| ADAUSDT | 16% | 9% | 34% | 0% |  |
| BTCUSDT | 15% | 11% | 37% | 0% | TURN↑ |
| OPUSDT | 15% | 7% | 38% | 0% | TURN↑ |
| XLMUSDT | 15% | 14% | 30% | 0% |  |
| SEIUSDT | 15% | 8% | 43% | 0% | TURN↑ |
| ETHUSDT | 15% | 12% | 33% | 0% |  |
| ATOMUSDT | 14% | 9% | 37% | 0% |  |
| AVAXUSDT | 13% | 11% | 33% | 0% |  |
| SUIUSDT | 13% | 8% | 34% | 0% |  |
| SOLUSDT | 13% | 11% | 32% | 0% |  |
| HBARUSDT | 12% | 11% | 27% | 0% |  |
| LINKUSDT | 11% | 12% | 29% | 0% |  |
| XRPUSDT | 11% | 13% | 27% | 0% |  |
| NEARUSDT | 10% | 6% | 34% | 0% |  |
