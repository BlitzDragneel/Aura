# UpScout / DownScout (hourly candles, 24-hour horizon) — forward record

Updated 2026-12-17 02:26 UTC. Predictions so far: 2988; scored (horizon passed): 2900. Models trained to 2026-12-01. Every prediction is written before its outcome is known. Information only: no bot trades these.

| Scout | forward AUC | flagged calls | hit rate when flagged | base rate | paper P&L of flags after costs |
|---|---|---|---|---|---|
| UpScout | 0.665 | 43 | 16.3% | 6.1% | +33 bp/trade |
| DownScout | 0.635 | 84 | 8.3% | 20.1% | -82 bp/trade |

Skill is real only if forward AUC stays above 0.55 and flagged hit rates stay above the base rate over hundreds of scored calls (history: UpScout AUC 0.61, DownScout 0.57 in 2025–26).

## Latest call (2026-12-17T01:00 UTC)

| coin | P(up move 24h) | P(down move 24h) | P(trend turns up) | P(trend turns down) | flags |
|---|---|---|---|---|---|
| NEARUSDT | 20% | 16% | 0% | 33% |  |
| BTCUSDT | 17% | 20% | 0% | 44% | TURN↓ |
| BNBUSDT | 17% | 18% | 0% | 38% | TURN↓ |
| LINKUSDT | 17% | 17% | 26% | 0% |  |
| SUIUSDT | 16% | 23% | 0% | 41% | TURN↓ |
| SOLUSDT | 16% | 19% | 32% | 0% |  |
| TRXUSDT | 16% | 18% | 30% | 0% |  |
| FILUSDT | 16% | 17% | 0% | 38% | TURN↓ |
| XRPUSDT | 16% | 22% | 31% | 0% |  |
| ETHUSDT | 16% | 20% | 31% | 0% |  |
| BCHUSDT | 15% | 19% | 29% | 0% |  |
| DOGEUSDT | 15% | 21% | 0% | 40% | TURN↓ |
| TIAUSDT | 15% | 14% | 35% | 0% |  |
| HBARUSDT | 14% | 21% | 33% | 0% |  |
| UNIUSDT | 14% | 18% | 0% | 35% |  |
| WIFUSDT | 14% | 16% | 26% | 0% |  |
| ATOMUSDT | 14% | 19% | 0% | 36% |  |
| SEIUSDT | 14% | 19% | 22% | 0% |  |
| XLMUSDT | 14% | 16% | 32% | 0% |  |
| AAVEUSDT | 14% | 18% | 0% | 34% |  |
| AVAXUSDT | 14% | 19% | 0% | 38% |  |
| ETCUSDT | 13% | 16% | 30% | 0% |  |
| INJUSDT | 13% | 16% | 26% | 0% |  |
| DOTUSDT | 13% | 18% | 27% | 0% |  |
| ADAUSDT | 13% | 19% | 0% | 36% |  |
| APTUSDT | 13% | 20% | 0% | 35% |  |
| ARBUSDT | 12% | 16% | 0% | 35% |  |
| OPUSDT | 11% | 18% | 0% | 37% |  |
| LTCUSDT | 11% | 18% | 21% | 0% |  |
