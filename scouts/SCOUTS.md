# UpScout / DownScout (hourly candles, 24-hour horizon) — forward record

Updated 2026-12-14 07:55 UTC. Predictions so far: 2843; scored (horizon passed): 2784. Models trained to 2026-12-01. Every prediction is written before its outcome is known. Information only: no bot trades these.

| Scout | forward AUC | flagged calls | hit rate when flagged | base rate | paper P&L of flags after costs |
|---|---|---|---|---|---|
| UpScout | 0.674 | 42 | 16.7% | 6.2% | +32 bp/trade |
| DownScout | 0.633 | 84 | 8.3% | 19.8% | -82 bp/trade |

Skill is real only if forward AUC stays above 0.55 and flagged hit rates stay above the base rate over hundreds of scored calls (history: UpScout AUC 0.61, DownScout 0.57 in 2025–26).

## Latest call (2026-12-14T06:00 UTC)

| coin | P(up move 24h) | P(down move 24h) | P(trend turns up) | P(trend turns down) | flags |
|---|---|---|---|---|---|
| TRXUSDT | 23% | 28% | 0% | 39% | TURN↓ |
| ADAUSDT | 20% | 15% | 0% | 31% |  |
| BNBUSDT | 19% | 14% | 30% | 0% |  |
| HBARUSDT | 19% | 19% | 0% | 36% |  |
| SEIUSDT | 18% | 21% | 0% | 40% | TURN↓ |
| INJUSDT | 17% | 21% | 0% | 33% |  |
| APTUSDT | 17% | 16% | 0% | 37% |  |
| SOLUSDT | 17% | 14% | 0% | 25% |  |
| AVAXUSDT | 17% | 15% | 30% | 0% |  |
| SUIUSDT | 16% | 15% | 27% | 0% |  |
| XRPUSDT | 16% | 14% | 27% | 0% |  |
| ARBUSDT | 16% | 22% | 0% | 34% |  |
| DOGEUSDT | 16% | 15% | 0% | 37% |  |
| TIAUSDT | 15% | 14% | 0% | 36% |  |
| ATOMUSDT | 15% | 16% | 20% | 0% |  |
| BTCUSDT | 15% | 12% | 26% | 0% |  |
| LINKUSDT | 14% | 16% | 0% | 29% |  |
| WIFUSDT | 14% | 19% | 0% | 36% |  |
| OPUSDT | 14% | 17% | 0% | 35% |  |
| NEARUSDT | 14% | 24% | 0% | 30% |  |
| FILUSDT | 13% | 15% | 0% | 35% |  |
| UNIUSDT | 13% | 19% | 0% | 39% | TURN↓ |
| ETCUSDT | 12% | 19% | 25% | 0% |  |
| AAVEUSDT | 12% | 19% | 0% | 38% | TURN↓ |
| ETHUSDT | 12% | 16% | 22% | 0% |  |
| BCHUSDT | 12% | 18% | 25% | 0% |  |
| XLMUSDT | 12% | 17% | 22% | 0% |  |
| DOTUSDT | 12% | 23% | 0% | 35% |  |
| LTCUSDT | 11% | 14% | 0% | 22% |  |
