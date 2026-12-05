# UpScout / DownScout (hourly candles, 24-hour horizon) — forward record

Updated 2026-12-05 00:59 UTC. Predictions so far: 2292; scored (horizon passed): 2204. Models trained to 2026-12-01. Every prediction is written before its outcome is known. Information only: no bot trades these.

| Scout | forward AUC | flagged calls | hit rate when flagged | base rate | paper P&L of flags after costs |
|---|---|---|---|---|---|
| UpScout | 0.692 | 14 | 28.6% | 5.4% | +251 bp/trade |
| DownScout | 0.606 | 75 | 9.3% | 22.1% | -99 bp/trade |

Skill is real only if forward AUC stays above 0.55 and flagged hit rates stay above the base rate over hundreds of scored calls (history: UpScout AUC 0.61, DownScout 0.57 in 2025–26).

## Latest call (2026-12-04T23:00 UTC)

| coin | P(up move 24h) | P(down move 24h) | P(trend turns up) | P(trend turns down) | flags |
|---|---|---|---|---|---|
| TIAUSDT | 63% | 6% | 66% | 0% | UP TURN↑ |
| BTCUSDT | 59% | 6% | 64% | 0% | UP TURN↑ |
| ETCUSDT | 57% | 8% | 62% | 0% | UP TURN↑ |
| LTCUSDT | 55% | 9% | 57% | 0% | UP TURN↑ |
| FILUSDT | 55% | 6% | 59% | 0% | UP TURN↑ |
| BNBUSDT | 54% | 9% | 56% | 0% | UP TURN↑ |
| XRPUSDT | 54% | 6% | 62% | 0% | UP TURN↑ |
| DOTUSDT | 50% | 8% | 51% | 0% | UP TURN↑ |
| ATOMUSDT | 48% | 9% | 52% | 0% | UP TURN↑ |
| XLMUSDT | 48% | 9% | 52% | 0% | UP TURN↑ |
| UNIUSDT | 48% | 11% | 50% | 0% | UP TURN↑ |
| SOLUSDT | 48% | 11% | 51% | 0% | UP TURN↑ |
| SEIUSDT | 46% | 9% | 54% | 0% | UP TURN↑ |
| AAVEUSDT | 43% | 10% | 53% | 0% | UP TURN↑ |
| DOGEUSDT | 42% | 12% | 52% | 0% | UP TURN↑ |
| TRXUSDT | 42% | 12% | 54% | 0% | UP TURN↑ |
| BCHUSDT | 40% | 13% | 51% | 0% | UP TURN↑ |
| LINKUSDT | 40% | 10% | 53% | 0% | UP TURN↑ |
| ADAUSDT | 39% | 12% | 51% | 0% | UP TURN↑ |
| AVAXUSDT | 35% | 10% | 49% | 0% | UP TURN↑ |
| ETHUSDT | 31% | 12% | 49% | 0% | UP TURN↑ |
| APTUSDT | 29% | 10% | 49% | 0% | UP TURN↑ |
| WIFUSDT | 25% | 7% | 46% | 0% | TURN↑ |
| INJUSDT | 25% | 7% | 46% | 0% | TURN↑ |
| OPUSDT | 24% | 9% | 43% | 0% | TURN↑ |
| HBARUSDT | 23% | 9% | 44% | 0% | TURN↑ |
| SUIUSDT | 22% | 10% | 47% | 0% | TURN↑ |
| NEARUSDT | 21% | 6% | 43% | 0% | TURN↑ |
| ARBUSDT | 20% | 7% | 42% | 0% | TURN↑ |
