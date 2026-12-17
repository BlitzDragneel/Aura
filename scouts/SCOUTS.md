# UpScout / DownScout (hourly candles, 24-hour horizon) — forward record

Updated 2026-12-17 09:51 UTC. Predictions so far: 3017; scored (horizon passed): 2900. Models trained to 2026-12-01. Every prediction is written before its outcome is known. Information only: no bot trades these.

| Scout | forward AUC | flagged calls | hit rate when flagged | base rate | paper P&L of flags after costs |
|---|---|---|---|---|---|
| UpScout | 0.665 | 43 | 16.3% | 6.1% | +33 bp/trade |
| DownScout | 0.635 | 84 | 8.3% | 20.1% | -82 bp/trade |

Skill is real only if forward AUC stays above 0.55 and flagged hit rates stay above the base rate over hundreds of scored calls (history: UpScout AUC 0.61, DownScout 0.57 in 2025–26).

## Latest call (2026-12-17T08:00 UTC)

| coin | P(up move 24h) | P(down move 24h) | P(trend turns up) | P(trend turns down) | flags |
|---|---|---|---|---|---|
| LINKUSDT | 21% | 17% | 0% | 30% |  |
| AAVEUSDT | 20% | 19% | 0% | 31% |  |
| TRXUSDT | 20% | 17% | 0% | 22% |  |
| DOGEUSDT | 18% | 16% | 0% | 34% |  |
| SEIUSDT | 17% | 20% | 0% | 32% |  |
| FILUSDT | 17% | 19% | 0% | 32% |  |
| SUIUSDT | 17% | 19% | 0% | 40% | TURN↓ |
| ADAUSDT | 17% | 18% | 0% | 32% |  |
| BNBUSDT | 17% | 13% | 0% | 27% |  |
| XRPUSDT | 16% | 16% | 0% | 36% |  |
| BTCUSDT | 16% | 17% | 0% | 31% |  |
| SOLUSDT | 15% | 16% | 0% | 32% |  |
| AVAXUSDT | 15% | 18% | 0% | 32% |  |
| INJUSDT | 14% | 18% | 0% | 32% |  |
| XLMUSDT | 14% | 14% | 0% | 31% |  |
| NEARUSDT | 14% | 11% | 0% | 34% |  |
| APTUSDT | 13% | 15% | 0% | 32% |  |
| ETHUSDT | 13% | 15% | 0% | 30% |  |
| TIAUSDT | 13% | 13% | 0% | 32% |  |
| ATOMUSDT | 13% | 16% | 0% | 28% |  |
| WIFUSDT | 13% | 14% | 0% | 39% | TURN↓ |
| HBARUSDT | 12% | 19% | 0% | 38% | TURN↓ |
| BCHUSDT | 12% | 16% | 0% | 30% |  |
| UNIUSDT | 12% | 16% | 0% | 32% |  |
| DOTUSDT | 12% | 18% | 0% | 34% |  |
| OPUSDT | 12% | 17% | 0% | 32% |  |
| ARBUSDT | 12% | 16% | 0% | 31% |  |
| LTCUSDT | 11% | 14% | 23% | 0% |  |
| ETCUSDT | 10% | 11% | 0% | 30% |  |
