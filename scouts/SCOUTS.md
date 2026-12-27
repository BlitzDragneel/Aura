# UpScout / DownScout (hourly candles, 24-hour horizon) — forward record

Updated 2026-12-27 14:39 UTC. Predictions so far: 5989; scored (horizon passed): 5268. Current models trained to 2026-12-01; historical rows may use earlier models. Every prediction is written before its outcome is known. Information only: no bot trades these.

| Scout | forward AUC | flagged calls | hit rate when flagged | base rate | paper P&L of flags after costs |
|---|---|---|---|---|---|
| UpScout | 0.582 | 53 | 15.1% | 7.3% | +3 bp/trade |
| DownScout | 0.641 | 92 | 7.6% | 15.1% | -148 bp/trade |

Skill is real only if forward AUC stays above 0.55 and flagged hit rates stay above the base rate over hundreds of scored calls (history: UpScout AUC 0.61, DownScout 0.57 in 2025–26).

## Latest call (2026-12-27T13:00 UTC)

| coin | P(up move 24h) | P(down move 24h) | P(trend turns up) | P(trend turns down) | flags |
|---|---|---|---|---|---|
| TRXUSDT | 22% | 18% | 0% | 36% |  |
| BNBUSDT | 22% | 18% | 0% | 42% | TURN↓ |
| BTCUSDT | 21% | 18% | 0% | 40% | TURN↓ |
| UNIUSDT | 19% | 14% | 0% | 28% |  |
| ETHUSDT | 18% | 15% | 0% | 39% | TURN↓ |
| BCHUSDT | 17% | 15% | 0% | 41% | TURN↓ |
| LTCUSDT | 17% | 16% | 0% | 42% | TURN↓ |
| XRPUSDT | 16% | 16% | 0% | 36% |  |
| AAVEUSDT | 16% | 15% | 0% | 39% | TURN↓ |
| LINKUSDT | 15% | 20% | 0% | 45% | TURN↓ |
| 1000PEPEUSDT | 15% | 21% | 26% | 0% |  |
| OPUSDT | 14% | 22% | 0% | 34% |  |
| HBARUSDT | 14% | 15% | 0% | 30% |  |
| XLMUSDT | 14% | 24% | 0% | 42% | TURN↓ |
| ADAUSDT | 14% | 18% | 0% | 36% |  |
| APTUSDT | 13% | 20% | 0% | 45% | TURN↓ |
| FILUSDT | 13% | 18% | 0% | 45% | TURN↓ |
| DOTUSDT | 13% | 22% | 0% | 41% | TURN↓ |
| SUIUSDT | 13% | 22% | 0% | 43% | TURN↓ |
| ARBUSDT | 12% | 18% | 26% | 0% |  |
| SOLUSDT | 12% | 19% | 0% | 44% | TURN↓ |
| DOGEUSDT | 12% | 17% | 23% | 0% |  |
| TIAUSDT | 12% | 19% | 0% | 39% | TURN↓ |
| SEIUSDT | 12% | 15% | 0% | 30% |  |
| INJUSDT | 12% | 17% | 0% | 34% |  |
| AVAXUSDT | 11% | 20% | 0% | 39% | TURN↓ |
| NEARUSDT | 11% | 22% | 24% | 0% |  |
| ETCUSDT | 11% | 22% | 0% | 45% | TURN↓ |
| WIFUSDT | 10% | 21% | 0% | 44% | TURN↓ |
| ATOMUSDT | 10% | 20% | 0% | 36% |  |
