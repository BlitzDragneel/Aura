# UpScout / DownScout (hourly candles, 24-hour horizon) — forward record

Updated 2026-12-06 17:10 UTC. Predictions so far: 2437; scored (horizon passed): 2320. Models trained to 2026-12-01. Every prediction is written before its outcome is known. Information only: no bot trades these.

| Scout | forward AUC | flagged calls | hit rate when flagged | base rate | paper P&L of flags after costs |
|---|---|---|---|---|---|
| UpScout | 0.680 | 39 | 12.8% | 5.3% | -22 bp/trade |
| DownScout | 0.618 | 75 | 9.3% | 23.7% | -99 bp/trade |

Skill is real only if forward AUC stays above 0.55 and flagged hit rates stay above the base rate over hundreds of scored calls (history: UpScout AUC 0.61, DownScout 0.57 in 2025–26).

## Latest call (2026-12-06T16:00 UTC)

| coin | P(up move 24h) | P(down move 24h) | P(trend turns up) | P(trend turns down) | flags |
|---|---|---|---|---|---|
| WIFUSDT | 11% | 34% | 0% | 45% | DOWN TURN↓ |
| HBARUSDT | 10% | 27% | 14% | 0% |  |
| BCHUSDT | 9% | 20% | 0% | 49% | TURN↓ |
| APTUSDT | 9% | 34% | 0% | 43% | DOWN TURN↓ |
| ETCUSDT | 8% | 18% | 0% | 37% |  |
| TIAUSDT | 8% | 23% | 0% | 31% |  |
| SOLUSDT | 8% | 18% | 0% | 40% | TURN↓ |
| XLMUSDT | 8% | 28% | 0% | 40% | DOWN TURN↓ |
| ARBUSDT | 8% | 28% | 0% | 40% | TURN↓ |
| LINKUSDT | 8% | 21% | 0% | 42% | TURN↓ |
| BNBUSDT | 8% | 17% | 0% | 34% |  |
| ETHUSDT | 8% | 18% | 0% | 39% | TURN↓ |
| XRPUSDT | 8% | 19% | 0% | 34% |  |
| BTCUSDT | 8% | 15% | 0% | 32% |  |
| INJUSDT | 8% | 25% | 0% | 47% | TURN↓ |
| AVAXUSDT | 8% | 17% | 0% | 36% |  |
| AAVEUSDT | 8% | 17% | 0% | 40% | TURN↓ |
| OPUSDT | 8% | 26% | 0% | 42% | TURN↓ |
| LTCUSDT | 7% | 18% | 0% | 49% | TURN↓ |
| DOGEUSDT | 7% | 20% | 0% | 46% | TURN↓ |
| ADAUSDT | 7% | 18% | 0% | 40% | TURN↓ |
| TRXUSDT | 7% | 21% | 0% | 46% | TURN↓ |
| SUIUSDT | 7% | 19% | 0% | 38% |  |
| SEIUSDT | 7% | 22% | 0% | 41% | TURN↓ |
| UNIUSDT | 7% | 19% | 0% | 38% |  |
| FILUSDT | 7% | 21% | 0% | 30% |  |
| ATOMUSDT | 7% | 15% | 0% | 33% |  |
| DOTUSDT | 6% | 26% | 0% | 35% |  |
| NEARUSDT | 6% | 25% | 0% | 39% | TURN↓ |
