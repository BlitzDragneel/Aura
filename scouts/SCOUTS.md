# UpScout / DownScout (hourly candles, 24-hour horizon) — forward record

Updated 2026-12-05 09:06 UTC. Predictions so far: 2321; scored (horizon passed): 2233. Models trained to 2026-12-01. Every prediction is written before its outcome is known. Information only: no bot trades these.

| Scout | forward AUC | flagged calls | hit rate when flagged | base rate | paper P&L of flags after costs |
|---|---|---|---|---|---|
| UpScout | 0.688 | 16 | 25.0% | 5.3% | +74 bp/trade |
| DownScout | 0.605 | 75 | 9.3% | 23.1% | -99 bp/trade |

Skill is real only if forward AUC stays above 0.55 and flagged hit rates stay above the base rate over hundreds of scored calls (history: UpScout AUC 0.61, DownScout 0.57 in 2025–26).

## Latest call (2026-12-05T08:00 UTC)

| coin | P(up move 24h) | P(down move 24h) | P(trend turns up) | P(trend turns down) | flags |
|---|---|---|---|---|---|
| ETCUSDT | 40% | 7% | 67% | 0% | UP TURN↑ |
| BNBUSDT | 27% | 7% | 52% | 0% | TURN↑ |
| TRXUSDT | 25% | 10% | 55% | 0% | TURN↑ |
| DOTUSDT | 25% | 6% | 51% | 0% | TURN↑ |
| XRPUSDT | 24% | 5% | 49% | 0% | TURN↑ |
| BTCUSDT | 22% | 7% | 55% | 0% | TURN↑ |
| DOGEUSDT | 19% | 8% | 45% | 0% | TURN↑ |
| LTCUSDT | 18% | 7% | 51% | 0% | TURN↑ |
| BCHUSDT | 18% | 10% | 56% | 0% | TURN↑ |
| SOLUSDT | 17% | 7% | 44% | 0% | TURN↑ |
| FILUSDT | 14% | 5% | 43% | 0% | TURN↑ |
| SEIUSDT | 14% | 6% | 49% | 0% | TURN↑ |
| AAVEUSDT | 13% | 7% | 43% | 0% | TURN↑ |
| LINKUSDT | 13% | 6% | 48% | 0% | TURN↑ |
| ADAUSDT | 12% | 8% | 35% | 0% |  |
| XLMUSDT | 12% | 6% | 30% | 0% |  |
| AVAXUSDT | 12% | 7% | 34% | 0% |  |
| ETHUSDT | 12% | 10% | 35% | 0% |  |
| ATOMUSDT | 12% | 7% | 36% | 0% |  |
| SUIUSDT | 11% | 5% | 30% | 0% |  |
| INJUSDT | 10% | 6% | 39% | 0% |  |
| UNIUSDT | 10% | 6% | 38% | 0% |  |
| TIAUSDT | 10% | 4% | 54% | 0% | TURN↑ |
| NEARUSDT | 10% | 6% | 29% | 0% |  |
| HBARUSDT | 10% | 5% | 30% | 0% |  |
| OPUSDT | 9% | 7% | 26% | 0% |  |
| ARBUSDT | 9% | 7% | 31% | 0% |  |
| WIFUSDT | 8% | 7% | 28% | 0% |  |
| APTUSDT | 7% | 7% | 25% | 0% |  |
