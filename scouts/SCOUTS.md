# UpScout / DownScout (hourly candles, 24-hour horizon) — forward record

Updated 2026-12-27 07:01 UTC. Predictions so far: 5779; scored (horizon passed): 5058. Current models trained to 2026-12-01; historical rows may use earlier models. Every prediction is written before its outcome is known. Information only: no bot trades these.

| Scout | forward AUC | flagged calls | hit rate when flagged | base rate | paper P&L of flags after costs |
|---|---|---|---|---|---|
| UpScout | 0.576 | 53 | 15.1% | 7.5% | +3 bp/trade |
| DownScout | 0.632 | 92 | 7.6% | 15.7% | -148 bp/trade |

Skill is real only if forward AUC stays above 0.55 and flagged hit rates stay above the base rate over hundreds of scored calls (history: UpScout AUC 0.61, DownScout 0.57 in 2025–26).

## Latest call (2026-12-27T06:00 UTC)

| coin | P(up move 24h) | P(down move 24h) | P(trend turns up) | P(trend turns down) | flags |
|---|---|---|---|---|---|
| BNBUSDT | 21% | 18% | 0% | 37% |  |
| XRPUSDT | 20% | 16% | 25% | 0% |  |
| SOLUSDT | 18% | 16% | 24% | 0% |  |
| LINKUSDT | 16% | 19% | 21% | 0% |  |
| UNIUSDT | 16% | 14% | 0% | 40% | TURN↓ |
| TRXUSDT | 16% | 16% | 0% | 35% |  |
| BTCUSDT | 16% | 14% | 27% | 0% |  |
| BCHUSDT | 16% | 13% | 21% | 0% |  |
| AAVEUSDT | 15% | 12% | 0% | 37% |  |
| INJUSDT | 14% | 14% | 0% | 39% | TURN↓ |
| ETHUSDT | 14% | 12% | 0% | 37% |  |
| HBARUSDT | 14% | 11% | 23% | 0% |  |
| XLMUSDT | 13% | 21% | 20% | 0% |  |
| TIAUSDT | 12% | 13% | 21% | 0% |  |
| LTCUSDT | 11% | 18% | 20% | 0% |  |
| NEARUSDT | 11% | 12% | 0% | 39% | TURN↓ |
| 1000PEPEUSDT | 11% | 18% | 26% | 0% |  |
| APTUSDT | 10% | 18% | 20% | 0% |  |
| OPUSDT | 10% | 20% | 19% | 0% |  |
| ADAUSDT | 10% | 17% | 19% | 0% |  |
| DOGEUSDT | 10% | 19% | 20% | 0% |  |
| FILUSDT | 9% | 18% | 21% | 0% |  |
| SEIUSDT | 9% | 17% | 20% | 0% |  |
| ETCUSDT | 9% | 23% | 19% | 0% |  |
| SUIUSDT | 9% | 18% | 19% | 0% |  |
| WIFUSDT | 9% | 21% | 19% | 0% |  |
| ATOMUSDT | 8% | 15% | 18% | 0% |  |
| AVAXUSDT | 8% | 16% | 18% | 0% |  |
| DOTUSDT | 7% | 18% | 18% | 0% |  |
| ARBUSDT | 7% | 19% | 18% | 0% |  |
