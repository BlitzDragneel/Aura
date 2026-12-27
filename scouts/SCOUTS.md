# UpScout / DownScout (hourly candles, 24-hour horizon) — forward record

Updated 2026-12-27 11:01 UTC. Predictions so far: 5899; scored (horizon passed): 5178. Current models trained to 2026-12-01; historical rows may use earlier models. Every prediction is written before its outcome is known. Information only: no bot trades these.

| Scout | forward AUC | flagged calls | hit rate when flagged | base rate | paper P&L of flags after costs |
|---|---|---|---|---|---|
| UpScout | 0.578 | 53 | 15.1% | 7.4% | +3 bp/trade |
| DownScout | 0.637 | 92 | 7.6% | 15.4% | -148 bp/trade |

Skill is real only if forward AUC stays above 0.55 and flagged hit rates stay above the base rate over hundreds of scored calls (history: UpScout AUC 0.61, DownScout 0.57 in 2025–26).

## Latest call (2026-12-27T10:00 UTC)

| coin | P(up move 24h) | P(down move 24h) | P(trend turns up) | P(trend turns down) | flags |
|---|---|---|---|---|---|
| BNBUSDT | 25% | 18% | 0% | 38% |  |
| BTCUSDT | 23% | 18% | 0% | 38% |  |
| XRPUSDT | 23% | 16% | 28% | 0% |  |
| BCHUSDT | 22% | 16% | 0% | 38% |  |
| ETHUSDT | 21% | 16% | 0% | 38% | TURN↓ |
| TRXUSDT | 20% | 20% | 0% | 30% |  |
| LINKUSDT | 18% | 18% | 0% | 37% |  |
| UNIUSDT | 18% | 14% | 0% | 31% |  |
| SOLUSDT | 17% | 18% | 0% | 38% | TURN↓ |
| AAVEUSDT | 17% | 14% | 0% | 35% |  |
| LTCUSDT | 15% | 19% | 0% | 41% | TURN↓ |
| XLMUSDT | 14% | 23% | 0% | 37% |  |
| HBARUSDT | 14% | 12% | 24% | 0% |  |
| INJUSDT | 13% | 16% | 0% | 39% | TURN↓ |
| FILUSDT | 12% | 17% | 0% | 40% | TURN↓ |
| TIAUSDT | 12% | 16% | 0% | 32% |  |
| OPUSDT | 12% | 20% | 24% | 0% |  |
| 1000PEPEUSDT | 12% | 17% | 24% | 0% |  |
| SEIUSDT | 11% | 15% | 21% | 0% |  |
| DOGEUSDT | 11% | 19% | 20% | 0% |  |
| ADAUSDT | 11% | 17% | 19% | 0% |  |
| APTUSDT | 11% | 19% | 0% | 35% |  |
| SUIUSDT | 11% | 17% | 0% | 35% |  |
| ETCUSDT | 11% | 20% | 24% | 0% |  |
| NEARUSDT | 10% | 16% | 20% | 0% |  |
| DOTUSDT | 10% | 18% | 0% | 34% |  |
| ATOMUSDT | 9% | 15% | 17% | 0% |  |
| ARBUSDT | 9% | 17% | 20% | 0% |  |
| WIFUSDT | 9% | 20% | 0% | 39% | TURN↓ |
| AVAXUSDT | 9% | 17% | 0% | 32% |  |
