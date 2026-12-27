# UpScout / DownScout (hourly candles, 24-hour horizon) — forward record

Updated 2026-12-27 06:01 UTC. Predictions so far: 5749; scored (horizon passed): 5028. Current models trained to 2026-12-01; historical rows may use earlier models. Every prediction is written before its outcome is known. Information only: no bot trades these.

| Scout | forward AUC | flagged calls | hit rate when flagged | base rate | paper P&L of flags after costs |
|---|---|---|---|---|---|
| UpScout | 0.574 | 53 | 15.1% | 7.5% | +3 bp/trade |
| DownScout | 0.630 | 92 | 7.6% | 15.8% | -148 bp/trade |

Skill is real only if forward AUC stays above 0.55 and flagged hit rates stay above the base rate over hundreds of scored calls (history: UpScout AUC 0.61, DownScout 0.57 in 2025–26).

## Latest call (2026-12-27T05:00 UTC)

| coin | P(up move 24h) | P(down move 24h) | P(trend turns up) | P(trend turns down) | flags |
|---|---|---|---|---|---|
| XRPUSDT | 19% | 16% | 24% | 0% |  |
| SOLUSDT | 18% | 18% | 19% | 0% |  |
| BNBUSDT | 17% | 13% | 0% | 35% |  |
| BTCUSDT | 17% | 17% | 23% | 0% |  |
| BCHUSDT | 16% | 15% | 18% | 0% |  |
| UNIUSDT | 16% | 15% | 0% | 40% | TURN↓ |
| LINKUSDT | 16% | 19% | 20% | 0% |  |
| INJUSDT | 16% | 14% | 21% | 0% |  |
| AAVEUSDT | 16% | 13% | 0% | 33% |  |
| ETHUSDT | 15% | 12% | 0% | 36% |  |
| TRXUSDT | 14% | 17% | 0% | 33% |  |
| HBARUSDT | 13% | 12% | 22% | 0% |  |
| XLMUSDT | 13% | 19% | 20% | 0% |  |
| LTCUSDT | 11% | 18% | 19% | 0% |  |
| TIAUSDT | 11% | 14% | 19% | 0% |  |
| 1000PEPEUSDT | 11% | 18% | 25% | 0% |  |
| NEARUSDT | 11% | 13% | 0% | 34% |  |
| OPUSDT | 11% | 17% | 19% | 0% |  |
| DOGEUSDT | 10% | 18% | 21% | 0% |  |
| ATOMUSDT | 10% | 16% | 18% | 0% |  |
| APTUSDT | 9% | 17% | 18% | 0% |  |
| ETCUSDT | 9% | 21% | 18% | 0% |  |
| FILUSDT | 9% | 18% | 18% | 0% |  |
| SEIUSDT | 9% | 15% | 18% | 0% |  |
| ADAUSDT | 8% | 17% | 17% | 0% |  |
| SUIUSDT | 8% | 18% | 16% | 0% |  |
| WIFUSDT | 8% | 19% | 17% | 0% |  |
| AVAXUSDT | 8% | 17% | 15% | 0% |  |
| ARBUSDT | 8% | 17% | 19% | 0% |  |
| DOTUSDT | 7% | 17% | 15% | 0% |  |
