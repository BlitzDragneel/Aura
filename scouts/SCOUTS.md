# UpScout / DownScout (hourly candles, 24-hour horizon) — forward record

Updated 2026-12-07 08:13 UTC. Predictions so far: 2495; scored (horizon passed): 2407. Models trained to 2026-12-01. Every prediction is written before its outcome is known. Information only: no bot trades these.

| Scout | forward AUC | flagged calls | hit rate when flagged | base rate | paper P&L of flags after costs |
|---|---|---|---|---|---|
| UpScout | 0.632 | 42 | 16.7% | 7.0% | +32 bp/trade |
| DownScout | 0.629 | 75 | 9.3% | 22.8% | -99 bp/trade |

Skill is real only if forward AUC stays above 0.55 and flagged hit rates stay above the base rate over hundreds of scored calls (history: UpScout AUC 0.61, DownScout 0.57 in 2025–26).

## Latest call (2026-12-07T07:00 UTC)

| coin | P(up move 24h) | P(down move 24h) | P(trend turns up) | P(trend turns down) | flags |
|---|---|---|---|---|---|
| BCHUSDT | 7% | 28% | 0% | 36% | DOWN |
| WIFUSDT | 7% | 23% | 11% | 0% |  |
| ATOMUSDT | 7% | 26% | 0% | 30% |  |
| TRXUSDT | 7% | 17% | 0% | 18% |  |
| LTCUSDT | 7% | 19% | 0% | 20% |  |
| HBARUSDT | 6% | 30% | 10% | 0% | DOWN |
| AAVEUSDT | 6% | 20% | 0% | 29% |  |
| ETCUSDT | 6% | 22% | 0% | 27% |  |
| BTCUSDT | 6% | 17% | 0% | 23% |  |
| XLMUSDT | 5% | 33% | 0% | 34% | DOWN |
| SOLUSDT | 5% | 20% | 10% | 0% |  |
| XRPUSDT | 5% | 21% | 0% | 30% |  |
| ETHUSDT | 5% | 19% | 0% | 35% |  |
| LINKUSDT | 5% | 20% | 0% | 24% |  |
| BNBUSDT | 5% | 18% | 0% | 24% |  |
| AVAXUSDT | 5% | 17% | 0% | 27% |  |
| SEIUSDT | 5% | 15% | 11% | 0% |  |
| NEARUSDT | 4% | 25% | 13% | 0% |  |
| APTUSDT | 4% | 18% | 11% | 0% |  |
| ADAUSDT | 4% | 14% | 0% | 34% |  |
| ARBUSDT | 4% | 17% | 11% | 0% |  |
| DOGEUSDT | 4% | 15% | 0% | 33% |  |
| DOTUSDT | 4% | 18% | 12% | 0% |  |
| OPUSDT | 4% | 13% | 11% | 0% |  |
| INJUSDT | 4% | 13% | 12% | 0% |  |
| SUIUSDT | 4% | 14% | 0% | 31% |  |
| FILUSDT | 4% | 14% | 0% | 20% |  |
| UNIUSDT | 4% | 13% | 0% | 25% |  |
| TIAUSDT | 4% | 13% | 0% | 15% |  |
