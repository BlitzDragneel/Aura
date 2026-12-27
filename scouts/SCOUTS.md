# UpScout / DownScout (hourly candles, 24-hour horizon) — forward record

Updated 2026-12-27 04:01 UTC. Predictions so far: 5689; scored (horizon passed): 4968. Current models trained to 2026-12-01; historical rows may use earlier models. Every prediction is written before its outcome is known. Information only: no bot trades these.

| Scout | forward AUC | flagged calls | hit rate when flagged | base rate | paper P&L of flags after costs |
|---|---|---|---|---|---|
| UpScout | 0.571 | 53 | 15.1% | 7.6% | +3 bp/trade |
| DownScout | 0.627 | 92 | 7.6% | 16.0% | -148 bp/trade |

Skill is real only if forward AUC stays above 0.55 and flagged hit rates stay above the base rate over hundreds of scored calls (history: UpScout AUC 0.61, DownScout 0.57 in 2025–26).

## Latest call (2026-12-27T03:00 UTC)

| coin | P(up move 24h) | P(down move 24h) | P(trend turns up) | P(trend turns down) | flags |
|---|---|---|---|---|---|
| XRPUSDT | 18% | 15% | 23% | 0% |  |
| BTCUSDT | 16% | 18% | 22% | 0% |  |
| BCHUSDT | 16% | 13% | 19% | 0% |  |
| TRXUSDT | 16% | 16% | 0% | 32% |  |
| BNBUSDT | 15% | 15% | 0% | 36% |  |
| AAVEUSDT | 15% | 12% | 0% | 33% |  |
| UNIUSDT | 15% | 15% | 0% | 42% | TURN↓ |
| SOLUSDT | 14% | 17% | 19% | 0% |  |
| INJUSDT | 14% | 13% | 0% | 29% |  |
| LINKUSDT | 14% | 19% | 19% | 0% |  |
| HBARUSDT | 14% | 10% | 22% | 0% |  |
| ETHUSDT | 14% | 15% | 0% | 38% | TURN↓ |
| XLMUSDT | 14% | 19% | 18% | 0% |  |
| LTCUSDT | 12% | 19% | 17% | 0% |  |
| 1000PEPEUSDT | 12% | 18% | 26% | 0% |  |
| TIAUSDT | 11% | 12% | 19% | 0% |  |
| ATOMUSDT | 11% | 16% | 20% | 0% |  |
| NEARUSDT | 10% | 11% | 0% | 34% |  |
| APTUSDT | 10% | 16% | 19% | 0% |  |
| SEIUSDT | 10% | 15% | 20% | 0% |  |
| OPUSDT | 9% | 17% | 18% | 0% |  |
| DOGEUSDT | 9% | 17% | 22% | 0% |  |
| ETCUSDT | 9% | 15% | 17% | 0% |  |
| AVAXUSDT | 9% | 17% | 0% | 32% |  |
| ADAUSDT | 9% | 16% | 17% | 0% |  |
| SUIUSDT | 8% | 17% | 20% | 0% |  |
| WIFUSDT | 8% | 18% | 20% | 0% |  |
| DOTUSDT | 8% | 18% | 17% | 0% |  |
| FILUSDT | 8% | 17% | 16% | 0% |  |
| ARBUSDT | 7% | 15% | 19% | 0% |  |
