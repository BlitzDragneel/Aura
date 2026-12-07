# Fast scouts (15-minute candles, 4-hour horizon) — forward record

Updated 2026-12-07 02:50 UTC. Predictions so far: 2610; scored (horizon passed): 2581. Models trained to 2026-11-03. Every prediction is written before its outcome is known. Information only: no bot trades these.

| Scout | forward AUC | flagged calls | hit rate when flagged | base rate | paper P&L of flags after costs |
|---|---|---|---|---|---|
| UpScout | 0.728 | 54 | 68.5% | 11.2% | +224 bp/trade |
| DownScout | 0.644 | 33 | 33.3% | 18.0% | -146 bp/trade |

Skill is real only if forward AUC stays above 0.55 and flagged hit rates stay above the base rate over hundreds of scored calls (history: UpScout AUC 0.61, DownScout 0.57 in 2025–26).

## Latest call (2026-12-07T02:30 UTC)

| coin | P(up move 4h) | P(down move 4h) | P(trend turns up) | P(trend turns down) | flags |
|---|---|---|---|---|---|
| AAVEUSDT | 12% | 12% | 0% | 35% |  |
| SOLUSDT | 11% | 13% | 0% | 30% |  |
| LTCUSDT | 11% | 12% | 0% | 31% |  |
| ATOMUSDT | 11% | 15% | 0% | 38% | TURN↓ |
| XLMUSDT | 10% | 12% | 0% | 35% |  |
| TRXUSDT | 10% | 12% | 0% | 28% |  |
| APTUSDT | 9% | 8% | 0% | 27% |  |
| OPUSDT | 9% | 9% | 0% | 28% |  |
| ARBUSDT | 9% | 7% | 17% | 0% |  |
| TIAUSDT | 9% | 14% | 0% | 37% |  |
| BCHUSDT | 9% | 10% | 0% | 27% |  |
| XRPUSDT | 9% | 11% | 0% | 30% |  |
| BTCUSDT | 9% | 10% | 0% | 30% |  |
| SEIUSDT | 8% | 10% | 0% | 30% |  |
| ADAUSDT | 8% | 10% | 0% | 28% |  |
| ETHUSDT | 8% | 10% | 0% | 30% |  |
| DOTUSDT | 8% | 9% | 0% | 28% |  |
| UNIUSDT | 8% | 12% | 0% | 30% |  |
| HBARUSDT | 8% | 7% | 0% | 26% |  |
| FILUSDT | 8% | 10% | 0% | 33% |  |
| INJUSDT | 8% | 9% | 18% | 0% |  |
| AVAXUSDT | 8% | 10% | 0% | 29% |  |
| NEARUSDT | 8% | 11% | 23% | 0% |  |
| SUIUSDT | 8% | 9% | 0% | 28% |  |
| DOGEUSDT | 8% | 8% | 0% | 30% |  |
| ETCUSDT | 7% | 9% | 0% | 28% |  |
| WIFUSDT | 7% | 7% | 0% | 29% |  |
| LINKUSDT | 7% | 9% | 0% | 28% |  |
| BNBUSDT | 7% | 10% | 0% | 31% |  |
