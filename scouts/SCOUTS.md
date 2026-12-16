# UpScout / DownScout (hourly candles, 24-hour horizon) — forward record

Updated 2026-12-16 01:13 UTC. Predictions so far: 2901; scored (horizon passed): 2842. Models trained to 2026-12-01. Every prediction is written before its outcome is known. Information only: no bot trades these.

| Scout | forward AUC | flagged calls | hit rate when flagged | base rate | paper P&L of flags after costs |
|---|---|---|---|---|---|
| UpScout | 0.669 | 42 | 16.7% | 6.1% | +32 bp/trade |
| DownScout | 0.637 | 84 | 8.3% | 20.4% | -82 bp/trade |

Skill is real only if forward AUC stays above 0.55 and flagged hit rates stay above the base rate over hundreds of scored calls (history: UpScout AUC 0.61, DownScout 0.57 in 2025–26).

## Latest call (2026-12-16T00:00 UTC)

| coin | P(up move 24h) | P(down move 24h) | P(trend turns up) | P(trend turns down) | flags |
|---|---|---|---|---|---|
| WIFUSDT | 27% | 15% | 44% | 0% | TURN↑ |
| BTCUSDT | 24% | 20% | 38% | 0% |  |
| DOGEUSDT | 23% | 19% | 41% | 0% | TURN↑ |
| XRPUSDT | 22% | 25% | 0% | 31% |  |
| SUIUSDT | 21% | 20% | 37% | 0% |  |
| SOLUSDT | 20% | 20% | 40% | 0% |  |
| BNBUSDT | 19% | 24% | 0% | 31% |  |
| TIAUSDT | 19% | 15% | 0% | 28% |  |
| TRXUSDT | 19% | 26% | 0% | 32% |  |
| HBARUSDT | 18% | 23% | 39% | 0% |  |
| NEARUSDT | 18% | 15% | 0% | 26% |  |
| FILUSDT | 18% | 16% | 0% | 31% |  |
| ATOMUSDT | 17% | 20% | 37% | 0% |  |
| LINKUSDT | 16% | 21% | 0% | 30% |  |
| ADAUSDT | 16% | 24% | 0% | 32% |  |
| SEIUSDT | 16% | 26% | 0% | 32% |  |
| INJUSDT | 16% | 15% | 37% | 0% |  |
| ETHUSDT | 15% | 25% | 0% | 28% |  |
| LTCUSDT | 15% | 22% | 0% | 34% |  |
| BCHUSDT | 15% | 22% | 0% | 24% |  |
| UNIUSDT | 15% | 18% | 0% | 33% |  |
| OPUSDT | 15% | 19% | 0% | 33% |  |
| ARBUSDT | 15% | 16% | 29% | 0% |  |
| XLMUSDT | 14% | 13% | 31% | 0% |  |
| AVAXUSDT | 14% | 23% | 0% | 24% |  |
| DOTUSDT | 14% | 19% | 31% | 0% |  |
| APTUSDT | 14% | 23% | 0% | 31% |  |
| AAVEUSDT | 13% | 17% | 30% | 0% |  |
| ETCUSDT | 12% | 16% | 0% | 26% |  |
