# UpScout / DownScout (hourly candles, 24-hour horizon) — forward record

Updated 2026-12-27 00:01 UTC. Predictions so far: 5569; scored (horizon passed): 4848. Current models trained to 2026-12-01; historical rows may use earlier models. Every prediction is written before its outcome is known. Information only: no bot trades these.

| Scout | forward AUC | flagged calls | hit rate when flagged | base rate | paper P&L of flags after costs |
|---|---|---|---|---|---|
| UpScout | 0.570 | 53 | 15.1% | 7.8% | +3 bp/trade |
| DownScout | 0.631 | 92 | 7.6% | 16.0% | -148 bp/trade |

Skill is real only if forward AUC stays above 0.55 and flagged hit rates stay above the base rate over hundreds of scored calls (history: UpScout AUC 0.61, DownScout 0.57 in 2025–26).

## Latest call (2026-12-26T23:00 UTC)

| coin | P(up move 24h) | P(down move 24h) | P(trend turns up) | P(trend turns down) | flags |
|---|---|---|---|---|---|
| UNIUSDT | 13% | 10% | 0% | 33% |  |
| TRXUSDT | 11% | 9% | 25% | 0% |  |
| BTCUSDT | 11% | 11% | 0% | 23% |  |
| BNBUSDT | 10% | 10% | 0% | 24% |  |
| XRPUSDT | 10% | 9% | 0% | 25% |  |
| ETHUSDT | 9% | 9% | 0% | 22% |  |
| AAVEUSDT | 9% | 7% | 0% | 20% |  |
| BCHUSDT | 8% | 8% | 0% | 19% |  |
| LTCUSDT | 8% | 10% | 0% | 26% |  |
| LINKUSDT | 8% | 8% | 0% | 26% |  |
| INJUSDT | 8% | 7% | 0% | 21% |  |
| SOLUSDT | 7% | 10% | 0% | 29% |  |
| HBARUSDT | 7% | 8% | 0% | 18% |  |
| SEIUSDT | 7% | 9% | 15% | 0% |  |
| TIAUSDT | 7% | 7% | 17% | 0% |  |
| ETCUSDT | 6% | 8% | 0% | 23% |  |
| NEARUSDT | 6% | 6% | 17% | 0% |  |
| OPUSDT | 6% | 9% | 15% | 0% |  |
| ADAUSDT | 6% | 8% | 15% | 0% |  |
| SUIUSDT | 6% | 8% | 14% | 0% |  |
| DOGEUSDT | 6% | 9% | 17% | 0% |  |
| 1000PEPEUSDT | 6% | 10% | 18% | 0% |  |
| APTUSDT | 6% | 9% | 0% | 25% |  |
| XLMUSDT | 6% | 7% | 0% | 19% |  |
| FILUSDT | 5% | 8% | 0% | 20% |  |
| AVAXUSDT | 5% | 8% | 0% | 24% |  |
| DOTUSDT | 5% | 8% | 0% | 21% |  |
| WIFUSDT | 5% | 7% | 14% | 0% |  |
| ATOMUSDT | 4% | 12% | 15% | 0% |  |
| ARBUSDT | 4% | 7% | 12% | 0% |  |
