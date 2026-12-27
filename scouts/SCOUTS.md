# UpScout / DownScout (hourly candles, 24-hour horizon) — forward record

Updated 2026-12-27 05:01 UTC. Predictions so far: 5719; scored (horizon passed): 4998. Current models trained to 2026-12-01; historical rows may use earlier models. Every prediction is written before its outcome is known. Information only: no bot trades these.

| Scout | forward AUC | flagged calls | hit rate when flagged | base rate | paper P&L of flags after costs |
|---|---|---|---|---|---|
| UpScout | 0.572 | 53 | 15.1% | 7.5% | +3 bp/trade |
| DownScout | 0.628 | 92 | 7.6% | 15.9% | -148 bp/trade |

Skill is real only if forward AUC stays above 0.55 and flagged hit rates stay above the base rate over hundreds of scored calls (history: UpScout AUC 0.61, DownScout 0.57 in 2025–26).

## Latest call (2026-12-27T04:00 UTC)

| coin | P(up move 24h) | P(down move 24h) | P(trend turns up) | P(trend turns down) | flags |
|---|---|---|---|---|---|
| XRPUSDT | 19% | 16% | 23% | 0% |  |
| SOLUSDT | 19% | 17% | 19% | 0% |  |
| BCHUSDT | 18% | 14% | 21% | 0% |  |
| BNBUSDT | 18% | 17% | 0% | 37% |  |
| BTCUSDT | 18% | 20% | 22% | 0% |  |
| LINKUSDT | 16% | 18% | 20% | 0% |  |
| ETHUSDT | 16% | 15% | 0% | 37% |  |
| AAVEUSDT | 16% | 14% | 0% | 36% |  |
| INJUSDT | 16% | 14% | 0% | 34% |  |
| TRXUSDT | 15% | 16% | 0% | 32% |  |
| UNIUSDT | 15% | 14% | 0% | 38% |  |
| XLMUSDT | 15% | 19% | 21% | 0% |  |
| HBARUSDT | 13% | 10% | 26% | 0% |  |
| LTCUSDT | 13% | 19% | 18% | 0% |  |
| ATOMUSDT | 12% | 15% | 19% | 0% |  |
| NEARUSDT | 12% | 11% | 0% | 35% |  |
| 1000PEPEUSDT | 11% | 18% | 27% | 0% |  |
| TIAUSDT | 11% | 12% | 20% | 0% |  |
| APTUSDT | 11% | 17% | 20% | 0% |  |
| OPUSDT | 10% | 17% | 21% | 0% |  |
| DOGEUSDT | 10% | 17% | 22% | 0% |  |
| SEIUSDT | 9% | 15% | 20% | 0% |  |
| ETCUSDT | 9% | 17% | 18% | 0% |  |
| WIFUSDT | 9% | 18% | 20% | 0% |  |
| ADAUSDT | 9% | 16% | 19% | 0% |  |
| SUIUSDT | 9% | 18% | 19% | 0% |  |
| FILUSDT | 9% | 16% | 19% | 0% |  |
| AVAXUSDT | 8% | 17% | 0% | 40% | TURN↓ |
| ARBUSDT | 8% | 16% | 19% | 0% |  |
| DOTUSDT | 8% | 17% | 16% | 0% |  |
