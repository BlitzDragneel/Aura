# UpScout / DownScout (hourly candles, 24-hour horizon) — forward record

Updated 2026-12-06 23:23 UTC. Predictions so far: 2466; scored (horizon passed): 2349. Models trained to 2026-12-01. Every prediction is written before its outcome is known. Information only: no bot trades these.

| Scout | forward AUC | flagged calls | hit rate when flagged | base rate | paper P&L of flags after costs |
|---|---|---|---|---|---|
| UpScout | 0.691 | 42 | 16.7% | 5.9% | +32 bp/trade |
| DownScout | 0.624 | 75 | 9.3% | 23.4% | -99 bp/trade |

Skill is real only if forward AUC stays above 0.55 and flagged hit rates stay above the base rate over hundreds of scored calls (history: UpScout AUC 0.61, DownScout 0.57 in 2025–26).

## Latest call (2026-12-06T22:00 UTC)

| coin | P(up move 24h) | P(down move 24h) | P(trend turns up) | P(trend turns down) | flags |
|---|---|---|---|---|---|
| LINKUSDT | 11% | 22% | 0% | 39% | TURN↓ |
| HBARUSDT | 10% | 18% | 0% | 38% |  |
| ETHUSDT | 10% | 14% | 0% | 42% | TURN↓ |
| BNBUSDT | 9% | 15% | 0% | 34% |  |
| BTCUSDT | 9% | 13% | 0% | 31% |  |
| WIFUSDT | 9% | 21% | 0% | 45% | TURN↓ |
| DOTUSDT | 9% | 25% | 0% | 45% | TURN↓ |
| SOLUSDT | 9% | 14% | 0% | 42% | TURN↓ |
| XRPUSDT | 9% | 14% | 0% | 39% | TURN↓ |
| TIAUSDT | 9% | 17% | 0% | 31% |  |
| ETCUSDT | 9% | 14% | 0% | 34% |  |
| UNIUSDT | 9% | 13% | 0% | 37% |  |
| LTCUSDT | 8% | 17% | 0% | 40% | TURN↓ |
| DOGEUSDT | 8% | 14% | 0% | 44% | TURN↓ |
| AVAXUSDT | 8% | 13% | 0% | 37% |  |
| SEIUSDT | 8% | 14% | 0% | 37% |  |
| XLMUSDT | 8% | 18% | 0% | 40% | TURN↓ |
| SUIUSDT | 8% | 12% | 0% | 43% | TURN↓ |
| ADAUSDT | 8% | 12% | 0% | 42% | TURN↓ |
| ARBUSDT | 8% | 17% | 0% | 41% | TURN↓ |
| FILUSDT | 8% | 21% | 0% | 38% |  |
| NEARUSDT | 8% | 24% | 0% | 34% |  |
| BCHUSDT | 8% | 17% | 0% | 42% | TURN↓ |
| APTUSDT | 8% | 20% | 0% | 41% | TURN↓ |
| INJUSDT | 8% | 18% | 0% | 38% |  |
| TRXUSDT | 8% | 19% | 0% | 40% | TURN↓ |
| AAVEUSDT | 8% | 14% | 0% | 38% | TURN↓ |
| OPUSDT | 7% | 14% | 0% | 42% | TURN↓ |
| ATOMUSDT | 7% | 13% | 0% | 36% |  |
