# UpScout / DownScout (hourly candles, 24-hour horizon) — forward record

Updated 2026-12-06 07:34 UTC. Predictions so far: 2408; scored (horizon passed): 2291. Models trained to 2026-12-01. Every prediction is written before its outcome is known. Information only: no bot trades these.

| Scout | forward AUC | flagged calls | hit rate when flagged | base rate | paper P&L of flags after costs |
|---|---|---|---|---|---|
| UpScout | 0.685 | 38 | 13.2% | 5.3% | -25 bp/trade |
| DownScout | 0.612 | 75 | 9.3% | 24.0% | -99 bp/trade |

Skill is real only if forward AUC stays above 0.55 and flagged hit rates stay above the base rate over hundreds of scored calls (history: UpScout AUC 0.61, DownScout 0.57 in 2025–26).

## Latest call (2026-12-06T06:00 UTC)

| coin | P(up move 24h) | P(down move 24h) | P(trend turns up) | P(trend turns down) | flags |
|---|---|---|---|---|---|
| FILUSDT | 14% | 11% | 0% | 24% |  |
| WIFUSDT | 12% | 15% | 0% | 49% | TURN↓ |
| HBARUSDT | 12% | 15% | 0% | 49% | TURN↓ |
| DOTUSDT | 12% | 13% | 0% | 48% | TURN↓ |
| TIAUSDT | 11% | 13% | 0% | 48% | TURN↓ |
| INJUSDT | 11% | 11% | 0% | 33% |  |
| BTCUSDT | 10% | 15% | 0% | 42% | TURN↓ |
| XLMUSDT | 10% | 18% | 0% | 55% | TURN↓ |
| BNBUSDT | 10% | 15% | 0% | 54% | TURN↓ |
| ADAUSDT | 10% | 11% | 0% | 45% | TURN↓ |
| SEIUSDT | 10% | 10% | 0% | 37% |  |
| LTCUSDT | 10% | 16% | 0% | 41% | TURN↓ |
| BCHUSDT | 9% | 14% | 0% | 50% | TURN↓ |
| DOGEUSDT | 9% | 12% | 0% | 51% | TURN↓ |
| ATOMUSDT | 9% | 10% | 0% | 43% | TURN↓ |
| LINKUSDT | 9% | 16% | 0% | 43% | TURN↓ |
| UNIUSDT | 9% | 11% | 0% | 37% |  |
| AVAXUSDT | 9% | 12% | 0% | 39% | TURN↓ |
| ETCUSDT | 9% | 15% | 0% | 50% | TURN↓ |
| AAVEUSDT | 9% | 13% | 0% | 47% | TURN↓ |
| APTUSDT | 9% | 15% | 0% | 48% | TURN↓ |
| SUIUSDT | 9% | 13% | 0% | 46% | TURN↓ |
| SOLUSDT | 9% | 12% | 0% | 43% | TURN↓ |
| OPUSDT | 9% | 13% | 0% | 37% |  |
| ARBUSDT | 9% | 14% | 0% | 44% | TURN↓ |
| XRPUSDT | 8% | 14% | 0% | 50% | TURN↓ |
| ETHUSDT | 7% | 13% | 0% | 43% | TURN↓ |
| NEARUSDT | 7% | 15% | 0% | 43% | TURN↓ |
| TRXUSDT | 6% | 20% | 0% | 52% | TURN↓ |
