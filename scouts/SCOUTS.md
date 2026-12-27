# UpScout / DownScout (hourly candles, 24-hour horizon) — forward record

Updated 2026-12-27 01:01 UTC. Predictions so far: 5599; scored (horizon passed): 4878. Current models trained to 2026-12-01; historical rows may use earlier models. Every prediction is written before its outcome is known. Information only: no bot trades these.

| Scout | forward AUC | flagged calls | hit rate when flagged | base rate | paper P&L of flags after costs |
|---|---|---|---|---|---|
| UpScout | 0.570 | 53 | 15.1% | 7.7% | +3 bp/trade |
| DownScout | 0.627 | 92 | 7.6% | 16.1% | -148 bp/trade |

Skill is real only if forward AUC stays above 0.55 and flagged hit rates stay above the base rate over hundreds of scored calls (history: UpScout AUC 0.61, DownScout 0.57 in 2025–26).

## Latest call (2026-12-27T00:00 UTC)

| coin | P(up move 24h) | P(down move 24h) | P(trend turns up) | P(trend turns down) | flags |
|---|---|---|---|---|---|
| TRXUSDT | 18% | 13% | 0% | 34% |  |
| XRPUSDT | 16% | 13% | 0% | 29% |  |
| LTCUSDT | 15% | 17% | 0% | 36% |  |
| LINKUSDT | 15% | 14% | 0% | 27% |  |
| UNIUSDT | 15% | 14% | 0% | 39% | TURN↓ |
| AAVEUSDT | 14% | 13% | 0% | 34% |  |
| HBARUSDT | 14% | 11% | 27% | 0% |  |
| BTCUSDT | 14% | 15% | 0% | 29% |  |
| BNBUSDT | 13% | 14% | 0% | 26% |  |
| ETHUSDT | 13% | 13% | 0% | 30% |  |
| INJUSDT | 13% | 12% | 0% | 29% |  |
| BCHUSDT | 12% | 14% | 0% | 24% |  |
| TIAUSDT | 12% | 11% | 22% | 0% |  |
| NEARUSDT | 11% | 11% | 0% | 24% |  |
| XLMUSDT | 11% | 16% | 0% | 29% |  |
| SOLUSDT | 11% | 14% | 0% | 32% |  |
| OPUSDT | 11% | 16% | 21% | 0% |  |
| ADAUSDT | 10% | 13% | 22% | 0% |  |
| 1000PEPEUSDT | 10% | 16% | 21% | 0% |  |
| SEIUSDT | 10% | 14% | 23% | 0% |  |
| APTUSDT | 10% | 14% | 0% | 32% |  |
| ETCUSDT | 10% | 15% | 0% | 35% |  |
| DOTUSDT | 10% | 16% | 0% | 27% |  |
| WIFUSDT | 9% | 15% | 19% | 0% |  |
| SUIUSDT | 9% | 17% | 22% | 0% |  |
| AVAXUSDT | 9% | 14% | 0% | 35% |  |
| DOGEUSDT | 9% | 16% | 20% | 0% |  |
| ATOMUSDT | 8% | 16% | 20% | 0% |  |
| FILUSDT | 8% | 15% | 18% | 0% |  |
| ARBUSDT | 6% | 14% | 19% | 0% |  |
