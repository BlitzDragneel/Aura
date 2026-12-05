# UpScout / DownScout (hourly candles, 24-hour horizon) — forward record

Updated 2026-12-05 18:00 UTC. Predictions so far: 2350; scored (horizon passed): 2262. Models trained to 2026-12-01. Every prediction is written before its outcome is known. Information only: no bot trades these.

| Scout | forward AUC | flagged calls | hit rate when flagged | base rate | paper P&L of flags after costs |
|---|---|---|---|---|---|
| UpScout | 0.688 | 16 | 25.0% | 5.3% | +74 bp/trade |
| DownScout | 0.609 | 75 | 9.3% | 24.1% | -99 bp/trade |

Skill is real only if forward AUC stays above 0.55 and flagged hit rates stay above the base rate over hundreds of scored calls (history: UpScout AUC 0.61, DownScout 0.57 in 2025–26).

## Latest call (2026-12-05T17:00 UTC)

| coin | P(up move 24h) | P(down move 24h) | P(trend turns up) | P(trend turns down) | flags |
|---|---|---|---|---|---|
| BCHUSDT | 41% | 6% | 67% | 0% | UP TURN↑ |
| LTCUSDT | 33% | 6% | 54% | 0% | UP TURN↑ |
| ETCUSDT | 30% | 6% | 45% | 0% | UP TURN↑ |
| BTCUSDT | 27% | 6% | 31% | 0% |  |
| DOGEUSDT | 26% | 5% | 46% | 0% | TURN↑ |
| BNBUSDT | 26% | 6% | 37% | 0% |  |
| TIAUSDT | 26% | 4% | 32% | 0% |  |
| XRPUSDT | 24% | 5% | 0% | 17% |  |
| SOLUSDT | 23% | 5% | 36% | 0% |  |
| TRXUSDT | 20% | 11% | 35% | 0% |  |
| INJUSDT | 19% | 5% | 42% | 0% | TURN↑ |
| LINKUSDT | 18% | 6% | 38% | 0% |  |
| ETHUSDT | 17% | 5% | 51% | 0% | TURN↑ |
| DOTUSDT | 16% | 4% | 33% | 0% |  |
| ADAUSDT | 16% | 5% | 27% | 0% |  |
| FILUSDT | 16% | 4% | 30% | 0% |  |
| AVAXUSDT | 15% | 5% | 32% | 0% |  |
| AAVEUSDT | 15% | 5% | 29% | 0% |  |
| SUIUSDT | 14% | 4% | 26% | 0% |  |
| XLMUSDT | 13% | 6% | 0% | 23% |  |
| APTUSDT | 13% | 5% | 30% | 0% |  |
| HBARUSDT | 13% | 5% | 0% | 23% |  |
| SEIUSDT | 13% | 5% | 33% | 0% |  |
| UNIUSDT | 13% | 4% | 32% | 0% |  |
| ARBUSDT | 12% | 5% | 22% | 0% |  |
| WIFUSDT | 12% | 4% | 30% | 0% |  |
| ATOMUSDT | 12% | 5% | 0% | 21% |  |
| NEARUSDT | 11% | 5% | 27% | 0% |  |
| OPUSDT | 11% | 5% | 29% | 0% |  |
