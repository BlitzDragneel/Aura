# UpScout / DownScout (hourly candles, 24-hour horizon) — forward record

Updated 2026-12-13 02:55 UTC. Predictions so far: 2785; scored (horizon passed): 2726. Models trained to 2026-12-01. Every prediction is written before its outcome is known. Information only: no bot trades these.

| Scout | forward AUC | flagged calls | hit rate when flagged | base rate | paper P&L of flags after costs |
|---|---|---|---|---|---|
| UpScout | 0.674 | 42 | 16.7% | 6.2% | +32 bp/trade |
| DownScout | 0.632 | 81 | 8.6% | 20.2% | -84 bp/trade |

Skill is real only if forward AUC stays above 0.55 and flagged hit rates stay above the base rate over hundreds of scored calls (history: UpScout AUC 0.61, DownScout 0.57 in 2025–26).

## Latest call (2026-12-13T01:00 UTC)

| coin | P(up move 24h) | P(down move 24h) | P(trend turns up) | P(trend turns down) | flags |
|---|---|---|---|---|---|
| TRXUSDT | 23% | 21% | 0% | 27% |  |
| AVAXUSDT | 17% | 12% | 25% | 0% |  |
| DOTUSDT | 16% | 12% | 0% | 28% |  |
| BCHUSDT | 16% | 13% | 0% | 29% |  |
| XLMUSDT | 14% | 12% | 28% | 0% |  |
| ETCUSDT | 14% | 16% | 0% | 27% |  |
| NEARUSDT | 14% | 27% | 24% | 0% |  |
| OPUSDT | 13% | 20% | 0% | 28% |  |
| ATOMUSDT | 13% | 16% | 0% | 23% |  |
| LTCUSDT | 12% | 15% | 0% | 27% |  |
| ADAUSDT | 12% | 27% | 23% | 0% |  |
| UNIUSDT | 11% | 21% | 0% | 36% |  |
| SUIUSDT | 11% | 20% | 20% | 0% |  |
| BNBUSDT | 11% | 14% | 0% | 27% |  |
| FILUSDT | 11% | 15% | 0% | 28% |  |
| AAVEUSDT | 11% | 13% | 0% | 26% |  |
| SEIUSDT | 10% | 35% | 0% | 40% | DOWN TURN↓ |
| ETHUSDT | 10% | 17% | 0% | 29% |  |
| LINKUSDT | 10% | 22% | 19% | 0% |  |
| TIAUSDT | 10% | 16% | 0% | 22% |  |
| ARBUSDT | 10% | 16% | 21% | 0% |  |
| WIFUSDT | 10% | 32% | 16% | 0% | DOWN |
| DOGEUSDT | 10% | 15% | 0% | 22% |  |
| SOLUSDT | 9% | 24% | 23% | 0% |  |
| HBARUSDT | 9% | 18% | 0% | 32% |  |
| APTUSDT | 8% | 22% | 0% | 33% |  |
| XRPUSDT | 8% | 20% | 21% | 0% |  |
| INJUSDT | 8% | 34% | 21% | 0% | DOWN |
| BTCUSDT | 8% | 17% | 0% | 27% |  |
