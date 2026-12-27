# UpScout / DownScout (hourly candles, 24-hour horizon) — forward record

Updated 2026-12-27 10:01 UTC. Predictions so far: 5869; scored (horizon passed): 5148. Current models trained to 2026-12-01; historical rows may use earlier models. Every prediction is written before its outcome is known. Information only: no bot trades these.

| Scout | forward AUC | flagged calls | hit rate when flagged | base rate | paper P&L of flags after costs |
|---|---|---|---|---|---|
| UpScout | 0.578 | 53 | 15.1% | 7.4% | +3 bp/trade |
| DownScout | 0.637 | 92 | 7.6% | 15.5% | -148 bp/trade |

Skill is real only if forward AUC stays above 0.55 and flagged hit rates stay above the base rate over hundreds of scored calls (history: UpScout AUC 0.61, DownScout 0.57 in 2025–26).

## Latest call (2026-12-27T09:00 UTC)

| coin | P(up move 24h) | P(down move 24h) | P(trend turns up) | P(trend turns down) | flags |
|---|---|---|---|---|---|
| XRPUSDT | 26% | 15% | 33% | 0% |  |
| BNBUSDT | 23% | 19% | 0% | 36% |  |
| BTCUSDT | 22% | 17% | 0% | 34% |  |
| BCHUSDT | 22% | 15% | 0% | 34% |  |
| ETHUSDT | 20% | 16% | 0% | 38% |  |
| TRXUSDT | 20% | 16% | 0% | 28% |  |
| UNIUSDT | 19% | 15% | 0% | 32% |  |
| SOLUSDT | 19% | 17% | 26% | 0% |  |
| LINKUSDT | 18% | 18% | 23% | 0% |  |
| AAVEUSDT | 18% | 13% | 0% | 34% |  |
| INJUSDT | 15% | 15% | 0% | 35% |  |
| XLMUSDT | 15% | 21% | 18% | 0% |  |
| TIAUSDT | 15% | 15% | 0% | 36% |  |
| LTCUSDT | 15% | 18% | 23% | 40% | TURN↓ |
| HBARUSDT | 14% | 13% | 22% | 0% |  |
| 1000PEPEUSDT | 13% | 16% | 24% | 0% |  |
| FILUSDT | 13% | 16% | 0% | 39% | TURN↓ |
| NEARUSDT | 12% | 13% | 0% | 27% |  |
| ADAUSDT | 12% | 16% | 21% | 0% |  |
| OPUSDT | 12% | 19% | 22% | 0% |  |
| DOGEUSDT | 12% | 18% | 22% | 0% |  |
| SEIUSDT | 11% | 13% | 19% | 0% |  |
| SUIUSDT | 11% | 16% | 0% | 33% |  |
| ETCUSDT | 11% | 18% | 26% | 0% |  |
| ATOMUSDT | 10% | 13% | 21% | 0% |  |
| APTUSDT | 10% | 17% | 20% | 0% |  |
| DOTUSDT | 10% | 17% | 0% | 32% |  |
| AVAXUSDT | 10% | 17% | 0% | 28% |  |
| WIFUSDT | 9% | 19% | 20% | 0% |  |
| ARBUSDT | 8% | 17% | 22% | 0% |  |
