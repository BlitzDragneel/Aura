# UpScout / DownScout (hourly candles, 24-hour horizon) — forward record

Updated 2026-12-27 12:01 UTC. Predictions so far: 5929; scored (horizon passed): 5208. Current models trained to 2026-12-01; historical rows may use earlier models. Every prediction is written before its outcome is known. Information only: no bot trades these.

| Scout | forward AUC | flagged calls | hit rate when flagged | base rate | paper P&L of flags after costs |
|---|---|---|---|---|---|
| UpScout | 0.579 | 53 | 15.1% | 7.3% | +3 bp/trade |
| DownScout | 0.638 | 92 | 7.6% | 15.3% | -148 bp/trade |

Skill is real only if forward AUC stays above 0.55 and flagged hit rates stay above the base rate over hundreds of scored calls (history: UpScout AUC 0.61, DownScout 0.57 in 2025–26).

## Latest call (2026-12-27T11:00 UTC)

| coin | P(up move 24h) | P(down move 24h) | P(trend turns up) | P(trend turns down) | flags |
|---|---|---|---|---|---|
| BNBUSDT | 23% | 18% | 0% | 38% |  |
| XRPUSDT | 22% | 17% | 0% | 34% |  |
| BTCUSDT | 20% | 18% | 0% | 36% |  |
| BCHUSDT | 20% | 16% | 0% | 35% |  |
| ETHUSDT | 20% | 17% | 0% | 40% | TURN↓ |
| TRXUSDT | 19% | 19% | 0% | 29% |  |
| SOLUSDT | 18% | 19% | 0% | 35% |  |
| LINKUSDT | 17% | 20% | 0% | 39% | TURN↓ |
| AAVEUSDT | 17% | 15% | 0% | 34% |  |
| UNIUSDT | 16% | 15% | 0% | 30% |  |
| LTCUSDT | 16% | 20% | 0% | 39% | TURN↓ |
| XLMUSDT | 14% | 24% | 0% | 36% |  |
| HBARUSDT | 14% | 15% | 0% | 25% |  |
| INJUSDT | 12% | 17% | 0% | 39% | TURN↓ |
| TIAUSDT | 12% | 18% | 0% | 31% |  |
| 1000PEPEUSDT | 12% | 19% | 26% | 0% |  |
| SUIUSDT | 12% | 19% | 0% | 35% |  |
| OPUSDT | 12% | 18% | 23% | 0% |  |
| APTUSDT | 12% | 21% | 0% | 34% |  |
| NEARUSDT | 11% | 15% | 21% | 0% |  |
| DOGEUSDT | 11% | 20% | 22% | 0% |  |
| ETCUSDT | 11% | 21% | 18% | 0% |  |
| FILUSDT | 11% | 17% | 0% | 39% | TURN↓ |
| DOTUSDT | 11% | 19% | 0% | 34% |  |
| SEIUSDT | 10% | 14% | 22% | 0% |  |
| ADAUSDT | 10% | 17% | 18% | 0% |  |
| AVAXUSDT | 9% | 19% | 0% | 29% |  |
| WIFUSDT | 9% | 20% | 0% | 35% |  |
| ATOMUSDT | 9% | 16% | 19% | 0% |  |
| ARBUSDT | 8% | 17% | 21% | 0% |  |
