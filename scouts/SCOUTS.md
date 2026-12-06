# UpScout / DownScout (hourly candles, 24-hour horizon) — forward record

Updated 2026-12-06 00:06 UTC. Predictions so far: 2379; scored (horizon passed): 2291. Models trained to 2026-12-01. Every prediction is written before its outcome is known. Information only: no bot trades these.

| Scout | forward AUC | flagged calls | hit rate when flagged | base rate | paper P&L of flags after costs |
|---|---|---|---|---|---|
| UpScout | 0.685 | 38 | 13.2% | 5.3% | -25 bp/trade |
| DownScout | 0.612 | 75 | 9.3% | 24.0% | -99 bp/trade |

Skill is real only if forward AUC stays above 0.55 and flagged hit rates stay above the base rate over hundreds of scored calls (history: UpScout AUC 0.61, DownScout 0.57 in 2025–26).

## Latest call (2026-12-05T23:00 UTC)

| coin | P(up move 24h) | P(down move 24h) | P(trend turns up) | P(trend turns down) | flags |
|---|---|---|---|---|---|
| HBARUSDT | 14% | 9% | 0% | 35% |  |
| ETCUSDT | 13% | 5% | 20% | 0% |  |
| BCHUSDT | 13% | 5% | 39% | 0% |  |
| BNBUSDT | 12% | 5% | 31% | 0% |  |
| XLMUSDT | 12% | 9% | 0% | 41% | TURN↓ |
| LTCUSDT | 12% | 5% | 39% | 0% |  |
| BTCUSDT | 12% | 5% | 38% | 0% |  |
| ADAUSDT | 11% | 4% | 20% | 0% |  |
| TRXUSDT | 11% | 11% | 37% | 0% |  |
| WIFUSDT | 10% | 5% | 0% | 29% |  |
| FILUSDT | 10% | 5% | 26% | 0% |  |
| DOGEUSDT | 10% | 4% | 25% | 0% |  |
| ETHUSDT | 10% | 6% | 33% | 0% |  |
| SEIUSDT | 10% | 4% | 18% | 0% |  |
| ATOMUSDT | 10% | 4% | 0% | 27% |  |
| SOLUSDT | 9% | 5% | 20% | 0% |  |
| AVAXUSDT | 9% | 4% | 21% | 0% |  |
| LINKUSDT | 9% | 5% | 29% | 0% |  |
| DOTUSDT | 9% | 4% | 0% | 27% |  |
| INJUSDT | 9% | 4% | 18% | 0% |  |
| XRPUSDT | 9% | 5% | 22% | 0% |  |
| SUIUSDT | 8% | 4% | 19% | 0% |  |
| TIAUSDT | 8% | 4% | 21% | 0% |  |
| APTUSDT | 8% | 5% | 19% | 0% |  |
| UNIUSDT | 8% | 4% | 23% | 0% |  |
| AAVEUSDT | 8% | 6% | 21% | 0% |  |
| OPUSDT | 7% | 5% | 22% | 0% |  |
| ARBUSDT | 6% | 4% | 0% | 24% |  |
| NEARUSDT | 6% | 4% | 21% | 0% |  |
