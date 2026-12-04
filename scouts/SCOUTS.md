# UpScout / DownScout (hourly candles, 24-hour horizon) — forward record

Updated 2026-12-04 09:10 UTC. Predictions so far: 2234; scored (horizon passed): 2175. Models trained to 2026-12-01. Every prediction is written before its outcome is known. Information only: no bot trades these.

| Scout | forward AUC | flagged calls | hit rate when flagged | base rate | paper P&L of flags after costs |
|---|---|---|---|---|---|
| UpScout | 0.697 | 14 | 28.6% | 5.5% | +251 bp/trade |
| DownScout | 0.598 | 75 | 9.3% | 21.3% | -99 bp/trade |

Skill is real only if forward AUC stays above 0.55 and flagged hit rates stay above the base rate over hundreds of scored calls (history: UpScout AUC 0.61, DownScout 0.57 in 2025–26).

## Latest call (2026-12-04T08:00 UTC)

| coin | P(up move 24h) | P(down move 24h) | P(trend turns up) | P(trend turns down) | flags |
|---|---|---|---|---|---|
| XRPUSDT | 32% | 16% | 29% | 0% | UP |
| NEARUSDT | 29% | 13% | 25% | 0% | UP |
| BTCUSDT | 25% | 13% | 30% | 0% |  |
| WIFUSDT | 23% | 14% | 0% | 28% |  |
| TRXUSDT | 21% | 17% | 26% | 0% |  |
| INJUSDT | 21% | 15% | 18% | 0% |  |
| ARBUSDT | 21% | 14% | 0% | 18% |  |
| DOTUSDT | 18% | 14% | 26% | 0% |  |
| BNBUSDT | 18% | 15% | 24% | 0% |  |
| SUIUSDT | 17% | 14% | 20% | 0% |  |
| UNIUSDT | 17% | 14% | 28% | 0% |  |
| OPUSDT | 16% | 13% | 19% | 0% |  |
| HBARUSDT | 15% | 16% | 22% | 0% |  |
| LTCUSDT | 15% | 14% | 23% | 0% |  |
| XLMUSDT | 15% | 18% | 23% | 0% |  |
| ETCUSDT | 15% | 16% | 24% | 0% |  |
| AVAXUSDT | 15% | 15% | 23% | 0% |  |
| DOGEUSDT | 15% | 13% | 21% | 0% |  |
| BCHUSDT | 14% | 11% | 25% | 0% |  |
| APTUSDT | 14% | 13% | 19% | 0% |  |
| SOLUSDT | 14% | 12% | 19% | 0% |  |
| ETHUSDT | 14% | 14% | 22% | 0% |  |
| FILUSDT | 14% | 12% | 0% | 19% |  |
| TIAUSDT | 13% | 12% | 24% | 0% |  |
| AAVEUSDT | 13% | 16% | 22% | 0% |  |
| LINKUSDT | 13% | 13% | 23% | 0% |  |
| ADAUSDT | 12% | 13% | 20% | 0% |  |
| SEIUSDT | 12% | 11% | 19% | 0% |  |
| ATOMUSDT | 11% | 18% | 21% | 0% |  |
