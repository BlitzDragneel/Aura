# UpScout / DownScout (hourly candles, 24-hour horizon) — forward record

Updated 2026-12-27 15:01 UTC. Predictions so far: 6019; scored (horizon passed): 5298. Current models trained to 2026-12-01; historical rows may use earlier models. Every prediction is written before its outcome is known. Information only: no bot trades these.

| Scout | forward AUC | flagged calls | hit rate when flagged | base rate | paper P&L of flags after costs |
|---|---|---|---|---|---|
| UpScout | 0.584 | 53 | 15.1% | 7.2% | +3 bp/trade |
| DownScout | 0.642 | 92 | 7.6% | 15.0% | -148 bp/trade |

Skill is real only if forward AUC stays above 0.55 and flagged hit rates stay above the base rate over hundreds of scored calls (history: UpScout AUC 0.61, DownScout 0.57 in 2025–26).

## Latest call (2026-12-27T14:00 UTC)

| coin | P(up move 24h) | P(down move 24h) | P(trend turns up) | P(trend turns down) | flags |
|---|---|---|---|---|---|
| BNBUSDT | 25% | 18% | 0% | 40% | TURN↓ |
| BTCUSDT | 24% | 18% | 0% | 34% |  |
| ETHUSDT | 23% | 16% | 0% | 37% |  |
| XRPUSDT | 22% | 16% | 0% | 34% |  |
| TRXUSDT | 21% | 18% | 0% | 34% |  |
| BCHUSDT | 20% | 16% | 0% | 41% | TURN↓ |
| AAVEUSDT | 19% | 16% | 0% | 37% |  |
| LTCUSDT | 19% | 17% | 0% | 39% | TURN↓ |
| UNIUSDT | 19% | 11% | 0% | 28% |  |
| LINKUSDT | 18% | 18% | 0% | 41% | TURN↓ |
| XLMUSDT | 18% | 23% | 0% | 41% | TURN↓ |
| OPUSDT | 16% | 19% | 0% | 37% |  |
| SOLUSDT | 16% | 17% | 0% | 39% | TURN↓ |
| INJUSDT | 16% | 16% | 0% | 37% |  |
| 1000PEPEUSDT | 16% | 17% | 27% | 0% |  |
| HBARUSDT | 16% | 14% | 0% | 26% |  |
| DOGEUSDT | 15% | 17% | 24% | 0% |  |
| ADAUSDT | 15% | 17% | 0% | 35% |  |
| NEARUSDT | 15% | 18% | 28% | 0% |  |
| FILUSDT | 15% | 17% | 0% | 39% | TURN↓ |
| APTUSDT | 14% | 17% | 0% | 38% | TURN↓ |
| ARBUSDT | 14% | 14% | 24% | 0% |  |
| TIAUSDT | 14% | 17% | 0% | 34% |  |
| AVAXUSDT | 14% | 18% | 0% | 32% |  |
| ETCUSDT | 14% | 20% | 0% | 42% | TURN↓ |
| SEIUSDT | 14% | 14% | 0% | 28% |  |
| DOTUSDT | 13% | 19% | 0% | 38% | TURN↓ |
| SUIUSDT | 13% | 19% | 0% | 36% |  |
| ATOMUSDT | 13% | 18% | 0% | 27% |  |
| WIFUSDT | 13% | 18% | 0% | 37% |  |
