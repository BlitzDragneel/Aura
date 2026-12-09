# Fast scouts (15-minute candles, 4-hour horizon) — forward record

Updated 2026-12-09 12:36 UTC. Predictions so far: 2755; scored (horizon passed): 2726. Models trained to 2026-11-03. Every prediction is written before its outcome is known. Information only: no bot trades these.

| Scout | forward AUC | flagged calls | hit rate when flagged | base rate | paper P&L of flags after costs |
|---|---|---|---|---|---|
| UpScout | 0.721 | 54 | 68.5% | 10.7% | +224 bp/trade |
| DownScout | 0.637 | 45 | 28.9% | 17.6% | -103 bp/trade |

Skill is real only if forward AUC stays above 0.55 and flagged hit rates stay above the base rate over hundreds of scored calls (history: UpScout AUC 0.61, DownScout 0.57 in 2025–26).

## Latest call (2026-12-09T12:15 UTC)

| coin | P(up move 4h) | P(down move 4h) | P(trend turns up) | P(trend turns down) | flags |
|---|---|---|---|---|---|
| TRXUSDT | 17% | 23% | 0% | 35% |  |
| ATOMUSDT | 15% | 25% | 24% | 0% |  |
| WIFUSDT | 15% | 22% | 23% | 0% |  |
| BTCUSDT | 13% | 21% | 0% | 41% | TURN↓ |
| ARBUSDT | 13% | 22% | 24% | 0% |  |
| HBARUSDT | 13% | 30% | 0% | 41% | DOWN TURN↓ |
| UNIUSDT | 13% | 25% | 0% | 40% | TURN↓ |
| BNBUSDT | 13% | 21% | 0% | 38% | TURN↓ |
| TIAUSDT | 13% | 24% | 22% | 0% |  |
| ETCUSDT | 12% | 24% | 0% | 39% | TURN↓ |
| APTUSDT | 12% | 24% | 22% | 0% |  |
| SOLUSDT | 12% | 22% | 0% | 42% | TURN↓ |
| LTCUSDT | 12% | 24% | 0% | 41% | TURN↓ |
| OPUSDT | 12% | 20% | 24% | 0% |  |
| LINKUSDT | 12% | 24% | 0% | 40% | TURN↓ |
| ETHUSDT | 12% | 20% | 0% | 39% | TURN↓ |
| AAVEUSDT | 12% | 23% | 0% | 44% | TURN↓ |
| FILUSDT | 12% | 23% | 23% | 0% |  |
| DOTUSDT | 12% | 24% | 0% | 38% | TURN↓ |
| AVAXUSDT | 12% | 23% | 0% | 40% | TURN↓ |
| ADAUSDT | 12% | 23% | 0% | 38% | TURN↓ |
| XRPUSDT | 12% | 22% | 21% | 0% |  |
| DOGEUSDT | 11% | 22% | 0% | 39% | TURN↓ |
| SUIUSDT | 11% | 22% | 0% | 38% | TURN↓ |
| BCHUSDT | 11% | 21% | 0% | 41% | TURN↓ |
| SEIUSDT | 10% | 21% | 19% | 0% |  |
| INJUSDT | 10% | 23% | 21% | 0% |  |
| XLMUSDT | 9% | 25% | 0% | 40% | TURN↓ |
| NEARUSDT | 8% | 18% | 22% | 0% |  |
