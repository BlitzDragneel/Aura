# UpScout / DownScout (hourly candles, 24-hour horizon) — forward record

Updated 2026-12-26 19:01 UTC. Predictions so far: 5419; scored (horizon passed): 4698. Current models trained to 2026-12-01; historical rows may use earlier models. Every prediction is written before its outcome is known. Information only: no bot trades these.

| Scout | forward AUC | flagged calls | hit rate when flagged | base rate | paper P&L of flags after costs |
|---|---|---|---|---|---|
| UpScout | 0.578 | 53 | 15.1% | 8.0% | +3 bp/trade |
| DownScout | 0.623 | 92 | 7.6% | 16.5% | -148 bp/trade |

Skill is real only if forward AUC stays above 0.55 and flagged hit rates stay above the base rate over hundreds of scored calls (history: UpScout AUC 0.61, DownScout 0.57 in 2025–26).

## Latest call (2026-12-26T18:00 UTC)

| coin | P(up move 24h) | P(down move 24h) | P(trend turns up) | P(trend turns down) | flags |
|---|---|---|---|---|---|
| BTCUSDT | 11% | 14% | 0% | 29% |  |
| XRPUSDT | 10% | 12% | 21% | 0% |  |
| HBARUSDT | 10% | 13% | 21% | 0% |  |
| TRXUSDT | 10% | 10% | 25% | 0% |  |
| AAVEUSDT | 9% | 10% | 0% | 25% |  |
| ETHUSDT | 9% | 13% | 0% | 28% |  |
| BNBUSDT | 9% | 11% | 0% | 26% |  |
| AVAXUSDT | 9% | 14% | 19% | 0% |  |
| BCHUSDT | 9% | 9% | 0% | 26% |  |
| LINKUSDT | 9% | 9% | 22% | 0% |  |
| UNIUSDT | 8% | 13% | 0% | 39% | TURN↓ |
| ETCUSDT | 8% | 10% | 20% | 0% |  |
| INJUSDT | 8% | 10% | 19% | 0% |  |
| SUIUSDT | 8% | 10% | 17% | 0% |  |
| SEIUSDT | 7% | 11% | 17% | 0% |  |
| OPUSDT | 7% | 11% | 18% | 0% |  |
| SOLUSDT | 7% | 10% | 20% | 0% |  |
| ADAUSDT | 7% | 9% | 18% | 0% |  |
| TIAUSDT | 7% | 9% | 19% | 0% |  |
| DOGEUSDT | 7% | 12% | 16% | 0% |  |
| XLMUSDT | 6% | 10% | 17% | 0% |  |
| FILUSDT | 6% | 9% | 16% | 0% |  |
| APTUSDT | 6% | 12% | 17% | 0% |  |
| DOTUSDT | 6% | 11% | 18% | 0% |  |
| WIFUSDT | 6% | 9% | 17% | 0% |  |
| LTCUSDT | 6% | 10% | 0% | 28% |  |
| 1000PEPEUSDT | 6% | 11% | 16% | 0% |  |
| NEARUSDT | 5% | 9% | 18% | 0% |  |
| ARBUSDT | 5% | 9% | 15% | 0% |  |
| ATOMUSDT | 5% | 11% | 16% | 0% |  |
