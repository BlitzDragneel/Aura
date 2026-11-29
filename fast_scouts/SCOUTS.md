# Fast scouts (15-minute candles, 4-hour horizon) — forward record

Updated 2026-11-29 19:07 UTC. Predictions so far: 2146; scored (horizon passed): 2117. Models trained to 2026-11-03. Every prediction is written before its outcome is known. Information only: no bot trades these.

| Scout | forward AUC | flagged calls | hit rate when flagged | base rate | paper P&L of flags after costs |
|---|---|---|---|---|---|
| UpScout | 0.701 | 36 | 77.8% | 11.2% | +235 bp/trade |
| DownScout | 0.630 | 29 | 27.6% | 19.1% | -193 bp/trade |

Skill is real only if forward AUC stays above 0.55 and flagged hit rates stay above the base rate over hundreds of scored calls (history: UpScout AUC 0.61, DownScout 0.57 in 2025–26).

## Latest call (2026-11-29T18:45 UTC)

| coin | P(up move 4h) | P(down move 4h) | P(trend turns up) | P(trend turns down) | flags |
|---|---|---|---|---|---|
| SOLUSDT | 17% | 17% | 0% | 39% | TURN↓ |
| DOGEUSDT | 17% | 20% | 0% | 40% | TURN↓ |
| BNBUSDT | 16% | 26% | 0% | 43% | DOWN TURN↓ |
| BTCUSDT | 16% | 25% | 0% | 43% | TURN↓ |
| HBARUSDT | 15% | 21% | 0% | 42% | TURN↓ |
| XRPUSDT | 15% | 19% | 0% | 40% | TURN↓ |
| LTCUSDT | 15% | 17% | 0% | 37% |  |
| BCHUSDT | 15% | 20% | 0% | 40% | TURN↓ |
| INJUSDT | 14% | 24% | 29% | 0% |  |
| ETHUSDT | 14% | 22% | 0% | 42% | TURN↓ |
| TRXUSDT | 13% | 23% | 27% | 0% |  |
| TIAUSDT | 13% | 23% | 0% | 40% | TURN↓ |
| LINKUSDT | 13% | 17% | 0% | 38% | TURN↓ |
| NEARUSDT | 13% | 25% | 0% | 45% | TURN↓ |
| ETCUSDT | 13% | 23% | 0% | 42% | TURN↓ |
| ATOMUSDT | 13% | 26% | 0% | 47% | DOWN TURN↓ |
| APTUSDT | 13% | 21% | 0% | 41% | TURN↓ |
| ADAUSDT | 13% | 21% | 0% | 41% | TURN↓ |
| AVAXUSDT | 13% | 21% | 0% | 42% | TURN↓ |
| SUIUSDT | 12% | 20% | 0% | 39% | TURN↓ |
| UNIUSDT | 12% | 18% | 0% | 39% | TURN↓ |
| AAVEUSDT | 12% | 23% | 0% | 44% | TURN↓ |
| DOTUSDT | 12% | 20% | 0% | 41% | TURN↓ |
| XLMUSDT | 12% | 24% | 29% | 0% |  |
| WIFUSDT | 10% | 15% | 0% | 38% | TURN↓ |
| ARBUSDT | 10% | 18% | 25% | 0% |  |
| FILUSDT | 10% | 19% | 0% | 41% | TURN↓ |
| SEIUSDT | 9% | 10% | 23% | 0% |  |
| OPUSDT | 8% | 10% | 21% | 0% |  |
