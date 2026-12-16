# UpScout / DownScout (hourly candles, 24-hour horizon) — forward record

Updated 2026-12-16 21:45 UTC. Predictions so far: 2959; scored (horizon passed): 2871. Models trained to 2026-12-01. Every prediction is written before its outcome is known. Information only: no bot trades these.

| Scout | forward AUC | flagged calls | hit rate when flagged | base rate | paper P&L of flags after costs |
|---|---|---|---|---|---|
| UpScout | 0.669 | 43 | 16.3% | 6.1% | +33 bp/trade |
| DownScout | 0.640 | 84 | 8.3% | 20.2% | -82 bp/trade |

Skill is real only if forward AUC stays above 0.55 and flagged hit rates stay above the base rate over hundreds of scored calls (history: UpScout AUC 0.61, DownScout 0.57 in 2025–26).

## Latest call (2026-12-16T20:00 UTC)

| coin | P(up move 24h) | P(down move 24h) | P(trend turns up) | P(trend turns down) | flags |
|---|---|---|---|---|---|
| NEARUSDT | 23% | 14% | 40% | 0% | TURN↑ |
| SOLUSDT | 16% | 28% | 33% | 0% |  |
| XRPUSDT | 15% | 30% | 31% | 0% | DOWN |
| BTCUSDT | 15% | 25% | 28% | 0% |  |
| BNBUSDT | 15% | 26% | 30% | 0% |  |
| BCHUSDT | 15% | 27% | 32% | 0% |  |
| LINKUSDT | 15% | 25% | 30% | 0% |  |
| TIAUSDT | 14% | 16% | 33% | 0% |  |
| ATOMUSDT | 14% | 31% | 30% | 0% | DOWN |
| DOGEUSDT | 14% | 28% | 29% | 0% | DOWN |
| TRXUSDT | 14% | 24% | 27% | 0% |  |
| SUIUSDT | 13% | 29% | 27% | 0% | DOWN |
| ADAUSDT | 13% | 30% | 25% | 0% | DOWN |
| WIFUSDT | 13% | 26% | 0% | 36% |  |
| LTCUSDT | 13% | 21% | 23% | 0% |  |
| HBARUSDT | 12% | 29% | 31% | 0% | DOWN |
| ETHUSDT | 12% | 25% | 31% | 0% |  |
| ARBUSDT | 12% | 22% | 18% | 0% |  |
| APTUSDT | 12% | 28% | 25% | 0% | DOWN |
| DOTUSDT | 12% | 22% | 31% | 0% |  |
| AVAXUSDT | 12% | 22% | 27% | 0% |  |
| UNIUSDT | 12% | 21% | 31% | 0% |  |
| FILUSDT | 12% | 22% | 0% | 35% |  |
| OPUSDT | 12% | 24% | 20% | 0% |  |
| XLMUSDT | 12% | 14% | 30% | 0% |  |
| AAVEUSDT | 11% | 23% | 28% | 0% |  |
| INJUSDT | 10% | 20% | 26% | 0% |  |
| SEIUSDT | 10% | 29% | 27% | 0% | DOWN |
| ETCUSDT | 10% | 19% | 29% | 0% |  |
