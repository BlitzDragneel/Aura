# UpScout / DownScout (hourly candles, 24-hour horizon) — forward record

Updated 2026-12-23 10:00 UTC. Predictions so far: 3771; scored (horizon passed): 3654. Current models trained to 2026-12-01; historical rows may use earlier models. Every prediction is written before its outcome is known. Information only: no bot trades these.

| Scout | forward AUC | flagged calls | hit rate when flagged | base rate | paper P&L of flags after costs |
|---|---|---|---|---|---|
| UpScout | 0.669 | 45 | 17.8% | 9.2% | +40 bp/trade |
| DownScout | 0.634 | 92 | 7.6% | 19.1% | -148 bp/trade |

Skill is real only if forward AUC stays above 0.55 and flagged hit rates stay above the base rate over hundreds of scored calls (history: UpScout AUC 0.61, DownScout 0.57 in 2025–26).

## Latest call (2026-12-23T09:00 UTC)

| coin | P(up move 24h) | P(down move 24h) | P(trend turns up) | P(trend turns down) | flags |
|---|---|---|---|---|---|
| TRXUSDT | 23% | 14% | 0% | 28% |  |
| XRPUSDT | 15% | 14% | 0% | 32% |  |
| ATOMUSDT | 15% | 14% | 0% | 28% |  |
| HBARUSDT | 15% | 14% | 0% | 27% |  |
| BCHUSDT | 15% | 13% | 0% | 28% |  |
| LTCUSDT | 15% | 15% | 28% | 0% |  |
| SEIUSDT | 14% | 13% | 0% | 32% |  |
| BTCUSDT | 14% | 16% | 0% | 29% |  |
| ETCUSDT | 14% | 14% | 0% | 27% |  |
| BNBUSDT | 14% | 15% | 0% | 32% |  |
| OPUSDT | 14% | 14% | 0% | 29% |  |
| DOGEUSDT | 14% | 14% | 0% | 32% |  |
| DOTUSDT | 14% | 13% | 0% | 27% |  |
| XLMUSDT | 14% | 13% | 0% | 28% |  |
| SOLUSDT | 14% | 14% | 0% | 32% |  |
| AVAXUSDT | 14% | 15% | 0% | 28% |  |
| ADAUSDT | 13% | 14% | 0% | 32% |  |
| SUIUSDT | 13% | 13% | 0% | 27% |  |
| AAVEUSDT | 13% | 14% | 27% | 0% |  |
| ETHUSDT | 13% | 15% | 0% | 30% |  |
| APTUSDT | 12% | 16% | 0% | 30% |  |
| ARBUSDT | 12% | 14% | 0% | 33% |  |
| TIAUSDT | 12% | 14% | 0% | 27% |  |
| INJUSDT | 12% | 14% | 0% | 32% |  |
| NEARUSDT | 12% | 13% | 0% | 27% |  |
| WIFUSDT | 11% | 13% | 0% | 31% |  |
| LINKUSDT | 11% | 15% | 0% | 32% |  |
| UNIUSDT | 10% | 15% | 21% | 0% |  |
| FILUSDT | 9% | 13% | 0% | 32% |  |
