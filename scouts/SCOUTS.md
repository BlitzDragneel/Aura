# UpScout / DownScout (hourly candles, 24-hour horizon) — forward record

Updated 2026-12-27 08:01 UTC. Predictions so far: 5809; scored (horizon passed): 5088. Current models trained to 2026-12-01; historical rows may use earlier models. Every prediction is written before its outcome is known. Information only: no bot trades these.

| Scout | forward AUC | flagged calls | hit rate when flagged | base rate | paper P&L of flags after costs |
|---|---|---|---|---|---|
| UpScout | 0.576 | 53 | 15.1% | 7.4% | +3 bp/trade |
| DownScout | 0.634 | 92 | 7.6% | 15.6% | -148 bp/trade |

Skill is real only if forward AUC stays above 0.55 and flagged hit rates stay above the base rate over hundreds of scored calls (history: UpScout AUC 0.61, DownScout 0.57 in 2025–26).

## Latest call (2026-12-27T07:00 UTC)

| coin | P(up move 24h) | P(down move 24h) | P(trend turns up) | P(trend turns down) | flags |
|---|---|---|---|---|---|
| XRPUSDT | 24% | 16% | 31% | 0% |  |
| BNBUSDT | 23% | 19% | 0% | 39% | TURN↓ |
| ETHUSDT | 21% | 13% | 0% | 38% |  |
| SOLUSDT | 21% | 17% | 27% | 0% |  |
| BTCUSDT | 21% | 18% | 30% | 0% |  |
| LINKUSDT | 20% | 19% | 25% | 0% |  |
| BCHUSDT | 19% | 14% | 21% | 0% |  |
| INJUSDT | 18% | 14% | 0% | 39% | TURN↓ |
| UNIUSDT | 18% | 15% | 0% | 36% |  |
| AAVEUSDT | 17% | 13% | 0% | 36% |  |
| HBARUSDT | 16% | 12% | 22% | 0% |  |
| TRXUSDT | 16% | 17% | 0% | 32% |  |
| XLMUSDT | 16% | 23% | 22% | 0% |  |
| LTCUSDT | 15% | 18% | 22% | 0% |  |
| TIAUSDT | 15% | 14% | 24% | 0% |  |
| 1000PEPEUSDT | 15% | 17% | 28% | 0% |  |
| APTUSDT | 13% | 20% | 21% | 0% |  |
| DOGEUSDT | 12% | 22% | 21% | 0% |  |
| ATOMUSDT | 12% | 14% | 21% | 0% |  |
| SUIUSDT | 12% | 18% | 20% | 0% |  |
| ETCUSDT | 12% | 21% | 21% | 0% |  |
| NEARUSDT | 12% | 12% | 0% | 35% |  |
| OPUSDT | 12% | 20% | 19% | 0% |  |
| SEIUSDT | 11% | 15% | 20% | 0% |  |
| ADAUSDT | 11% | 17% | 22% | 0% |  |
| WIFUSDT | 11% | 20% | 19% | 0% |  |
| FILUSDT | 10% | 17% | 19% | 0% |  |
| DOTUSDT | 10% | 18% | 20% | 0% |  |
| ARBUSDT | 9% | 18% | 20% | 0% |  |
| AVAXUSDT | 9% | 15% | 20% | 0% |  |
