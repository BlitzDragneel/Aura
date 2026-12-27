# UpScout / DownScout (hourly candles, 24-hour horizon) — forward record

Updated 2026-12-27 13:01 UTC. Predictions so far: 5959; scored (horizon passed): 5238. Current models trained to 2026-12-01; historical rows may use earlier models. Every prediction is written before its outcome is known. Information only: no bot trades these.

| Scout | forward AUC | flagged calls | hit rate when flagged | base rate | paper P&L of flags after costs |
|---|---|---|---|---|---|
| UpScout | 0.580 | 53 | 15.1% | 7.3% | +3 bp/trade |
| DownScout | 0.639 | 92 | 7.6% | 15.2% | -148 bp/trade |

Skill is real only if forward AUC stays above 0.55 and flagged hit rates stay above the base rate over hundreds of scored calls (history: UpScout AUC 0.61, DownScout 0.57 in 2025–26).

## Latest call (2026-12-27T12:00 UTC)

| coin | P(up move 24h) | P(down move 24h) | P(trend turns up) | P(trend turns down) | flags |
|---|---|---|---|---|---|
| BNBUSDT | 28% | 18% | 0% | 37% |  |
| XRPUSDT | 23% | 16% | 0% | 32% |  |
| BTCUSDT | 23% | 18% | 0% | 32% |  |
| TRXUSDT | 21% | 20% | 0% | 29% |  |
| ETHUSDT | 21% | 16% | 0% | 35% |  |
| BCHUSDT | 19% | 16% | 0% | 36% |  |
| AAVEUSDT | 19% | 15% | 0% | 36% |  |
| UNIUSDT | 17% | 14% | 0% | 30% |  |
| LINKUSDT | 17% | 19% | 0% | 37% |  |
| SOLUSDT | 15% | 18% | 0% | 36% |  |
| LTCUSDT | 15% | 19% | 0% | 39% | TURN↓ |
| XLMUSDT | 14% | 23% | 0% | 38% |  |
| INJUSDT | 14% | 18% | 0% | 40% | TURN↓ |
| HBARUSDT | 13% | 14% | 0% | 25% |  |
| TIAUSDT | 13% | 15% | 0% | 34% |  |
| 1000PEPEUSDT | 13% | 19% | 26% | 0% |  |
| DOGEUSDT | 12% | 18% | 21% | 0% |  |
| NEARUSDT | 12% | 13% | 19% | 0% |  |
| OPUSDT | 11% | 18% | 0% | 39% | TURN↓ |
| SEIUSDT | 11% | 14% | 0% | 24% |  |
| ADAUSDT | 11% | 16% | 0% | 30% |  |
| APTUSDT | 11% | 18% | 0% | 39% | TURN↓ |
| FILUSDT | 11% | 17% | 0% | 39% | TURN↓ |
| DOTUSDT | 11% | 20% | 0% | 41% | TURN↓ |
| SUIUSDT | 11% | 17% | 0% | 34% |  |
| WIFUSDT | 10% | 18% | 0% | 36% |  |
| ETCUSDT | 10% | 19% | 0% | 38% | TURN↓ |
| ARBUSDT | 10% | 17% | 19% | 0% |  |
| ATOMUSDT | 9% | 15% | 0% | 23% |  |
| AVAXUSDT | 9% | 16% | 0% | 28% |  |
