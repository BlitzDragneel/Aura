# UpScout / DownScout (hourly candles, 24-hour horizon) — forward record

Updated 2026-12-16 12:27 UTC. Predictions so far: 2930; scored (horizon passed): 2871. Models trained to 2026-12-01. Every prediction is written before its outcome is known. Information only: no bot trades these.

| Scout | forward AUC | flagged calls | hit rate when flagged | base rate | paper P&L of flags after costs |
|---|---|---|---|---|---|
| UpScout | 0.669 | 43 | 16.3% | 6.1% | +33 bp/trade |
| DownScout | 0.640 | 84 | 8.3% | 20.2% | -82 bp/trade |

Skill is real only if forward AUC stays above 0.55 and flagged hit rates stay above the base rate over hundreds of scored calls (history: UpScout AUC 0.61, DownScout 0.57 in 2025–26).

## Latest call (2026-12-16T11:00 UTC)

| coin | P(up move 24h) | P(down move 24h) | P(trend turns up) | P(trend turns down) | flags |
|---|---|---|---|---|---|
| NEARUSDT | 37% | 11% | 43% | 0% | UP TURN↑ |
| ATOMUSDT | 27% | 22% | 39% | 0% |  |
| SUIUSDT | 26% | 21% | 39% | 0% |  |
| BNBUSDT | 26% | 21% | 39% | 0% |  |
| BTCUSDT | 25% | 18% | 39% | 0% |  |
| FILUSDT | 24% | 14% | 0% | 27% |  |
| DOGEUSDT | 24% | 19% | 38% | 0% |  |
| WIFUSDT | 23% | 18% | 0% | 27% |  |
| XRPUSDT | 22% | 20% | 38% | 0% |  |
| SOLUSDT | 22% | 20% | 28% | 0% |  |
| TIAUSDT | 22% | 13% | 0% | 27% |  |
| SEIUSDT | 21% | 23% | 38% | 0% |  |
| APTUSDT | 20% | 22% | 32% | 0% |  |
| UNIUSDT | 19% | 16% | 43% | 0% | TURN↑ |
| LINKUSDT | 19% | 17% | 34% | 0% |  |
| ETHUSDT | 19% | 21% | 33% | 0% |  |
| ETCUSDT | 19% | 17% | 0% | 25% |  |
| ARBUSDT | 19% | 17% | 0% | 25% |  |
| OPUSDT | 18% | 18% | 0% | 25% |  |
| LTCUSDT | 18% | 17% | 0% | 27% |  |
| BCHUSDT | 17% | 22% | 32% | 0% |  |
| DOTUSDT | 17% | 21% | 0% | 25% |  |
| ADAUSDT | 17% | 20% | 33% | 0% |  |
| AVAXUSDT | 17% | 21% | 0% | 23% |  |
| INJUSDT | 16% | 14% | 0% | 21% |  |
| HBARUSDT | 16% | 22% | 32% | 0% |  |
| XLMUSDT | 15% | 11% | 37% | 0% |  |
| TRXUSDT | 14% | 26% | 0% | 32% |  |
| AAVEUSDT | 12% | 13% | 28% | 0% |  |
