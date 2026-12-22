# UpScout / DownScout (hourly candles, 24-hour horizon) — forward record

Updated 2026-12-22 08:55 UTC. Predictions so far: 3655; scored (horizon passed): 3567. Current models trained to 2026-12-01; historical rows may use earlier models. Every prediction is written before its outcome is known. Information only: no bot trades these.

| Scout | forward AUC | flagged calls | hit rate when flagged | base rate | paper P&L of flags after costs |
|---|---|---|---|---|---|
| UpScout | 0.669 | 45 | 17.8% | 8.9% | +40 bp/trade |
| DownScout | 0.632 | 92 | 7.6% | 19.5% | -148 bp/trade |

Skill is real only if forward AUC stays above 0.55 and flagged hit rates stay above the base rate over hundreds of scored calls (history: UpScout AUC 0.61, DownScout 0.57 in 2025–26).

## Latest call (2026-12-22T07:00 UTC)

| coin | P(up move 24h) | P(down move 24h) | P(trend turns up) | P(trend turns down) | flags |
|---|---|---|---|---|---|
| NEARUSDT | 20% | 11% | 29% | 0% |  |
| TRXUSDT | 20% | 16% | 28% | 0% |  |
| BNBUSDT | 15% | 13% | 0% | 26% |  |
| ETCUSDT | 15% | 13% | 0% | 28% |  |
| XRPUSDT | 14% | 12% | 26% | 0% |  |
| INJUSDT | 14% | 15% | 0% | 29% |  |
| BCHUSDT | 14% | 15% | 0% | 31% |  |
| SOLUSDT | 14% | 12% | 25% | 0% |  |
| ETHUSDT | 14% | 13% | 25% | 0% |  |
| LINKUSDT | 14% | 14% | 23% | 0% |  |
| AAVEUSDT | 14% | 14% | 0% | 27% |  |
| DOGEUSDT | 14% | 11% | 27% | 0% |  |
| ATOMUSDT | 14% | 13% | 24% | 0% |  |
| UNIUSDT | 14% | 13% | 25% | 0% |  |
| SUIUSDT | 14% | 10% | 24% | 0% |  |
| AVAXUSDT | 13% | 13% | 25% | 0% |  |
| BTCUSDT | 13% | 11% | 0% | 27% |  |
| HBARUSDT | 13% | 12% | 23% | 0% |  |
| TIAUSDT | 13% | 11% | 25% | 0% |  |
| ADAUSDT | 13% | 12% | 24% | 0% |  |
| OPUSDT | 13% | 10% | 23% | 0% |  |
| APTUSDT | 13% | 11% | 22% | 0% |  |
| LTCUSDT | 12% | 14% | 22% | 0% |  |
| XLMUSDT | 12% | 10% | 23% | 0% |  |
| SEIUSDT | 12% | 11% | 0% | 25% |  |
| ARBUSDT | 12% | 11% | 23% | 0% |  |
| DOTUSDT | 12% | 11% | 25% | 0% |  |
| FILUSDT | 11% | 13% | 19% | 0% |  |
| WIFUSDT | 11% | 9% | 24% | 0% |  |
