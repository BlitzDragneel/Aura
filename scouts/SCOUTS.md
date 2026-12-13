# UpScout / DownScout (hourly candles, 24-hour horizon) — forward record

Updated 2026-12-13 17:44 UTC. Predictions so far: 2814; scored (horizon passed): 2755. Models trained to 2026-12-01. Every prediction is written before its outcome is known. Information only: no bot trades these.

| Scout | forward AUC | flagged calls | hit rate when flagged | base rate | paper P&L of flags after costs |
|---|---|---|---|---|---|
| UpScout | 0.672 | 42 | 16.7% | 6.2% | +32 bp/trade |
| DownScout | 0.637 | 81 | 8.6% | 20.0% | -84 bp/trade |

Skill is real only if forward AUC stays above 0.55 and flagged hit rates stay above the base rate over hundreds of scored calls (history: UpScout AUC 0.61, DownScout 0.57 in 2025–26).

## Latest call (2026-12-13T16:00 UTC)

| coin | P(up move 24h) | P(down move 24h) | P(trend turns up) | P(trend turns down) | flags |
|---|---|---|---|---|---|
| TRXUSDT | 26% | 24% | 0% | 35% |  |
| BNBUSDT | 21% | 13% | 31% | 0% |  |
| DOTUSDT | 21% | 12% | 0% | 30% |  |
| ETCUSDT | 20% | 22% | 0% | 32% |  |
| AVAXUSDT | 20% | 11% | 0% | 30% |  |
| DOGEUSDT | 19% | 12% | 0% | 26% |  |
| XLMUSDT | 18% | 13% | 0% | 28% |  |
| BTCUSDT | 18% | 12% | 27% | 0% |  |
| ETHUSDT | 17% | 13% | 0% | 29% |  |
| BCHUSDT | 17% | 15% | 29% | 0% |  |
| LTCUSDT | 17% | 11% | 32% | 0% |  |
| ATOMUSDT | 17% | 14% | 34% | 0% |  |
| UNIUSDT | 16% | 14% | 0% | 28% |  |
| FILUSDT | 16% | 12% | 0% | 27% |  |
| APTUSDT | 15% | 15% | 28% | 0% |  |
| HBARUSDT | 14% | 12% | 0% | 33% |  |
| TIAUSDT | 14% | 16% | 38% | 0% |  |
| ADAUSDT | 13% | 14% | 29% | 0% |  |
| ARBUSDT | 13% | 13% | 0% | 32% |  |
| SUIUSDT | 13% | 11% | 0% | 26% |  |
| OPUSDT | 13% | 13% | 0% | 30% |  |
| XRPUSDT | 12% | 15% | 0% | 30% |  |
| SEIUSDT | 12% | 19% | 0% | 42% | TURN↓ |
| INJUSDT | 12% | 22% | 28% | 0% |  |
| AAVEUSDT | 12% | 13% | 0% | 21% |  |
| SOLUSDT | 11% | 16% | 0% | 23% |  |
| LINKUSDT | 11% | 14% | 0% | 29% |  |
| WIFUSDT | 9% | 20% | 0% | 35% |  |
| NEARUSDT | 8% | 19% | 0% | 33% |  |
