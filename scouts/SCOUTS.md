# UpScout / DownScout (hourly candles, 24-hour horizon) — forward record

Updated 2026-12-24 17:45 UTC. Predictions so far: 3919; scored (horizon passed): 3799. Current models trained to 2026-12-01; historical rows may use earlier models. Every prediction is written before its outcome is known. Information only: no bot trades these.

| Scout | forward AUC | flagged calls | hit rate when flagged | base rate | paper P&L of flags after costs |
|---|---|---|---|---|---|
| UpScout | 0.654 | 45 | 17.8% | 9.7% | +40 bp/trade |
| DownScout | 0.630 | 92 | 7.6% | 18.3% | -148 bp/trade |

Skill is real only if forward AUC stays above 0.55 and flagged hit rates stay above the base rate over hundreds of scored calls (history: UpScout AUC 0.61, DownScout 0.57 in 2025–26).

## Latest call (2026-12-24T16:00 UTC)

| coin | P(up move 24h) | P(down move 24h) | P(trend turns up) | P(trend turns down) | flags |
|---|---|---|---|---|---|
| HBARUSDT | 32% | 8% | 0% | 14% | UP |
| TRXUSDT | 30% | 9% | 0% | 16% | UP |
| XLMUSDT | 29% | 7% | 0% | 16% | UP |
| DOTUSDT | 26% | 6% | 0% | 14% |  |
| XRPUSDT | 25% | 9% | 0% | 17% |  |
| AVAXUSDT | 25% | 8% | 0% | 13% |  |
| ADAUSDT | 24% | 7% | 0% | 14% |  |
| BTCUSDT | 24% | 10% | 0% | 16% |  |
| LTCUSDT | 24% | 5% | 35% | 0% |  |
| SEIUSDT | 23% | 6% | 0% | 16% |  |
| BNBUSDT | 22% | 10% | 0% | 15% |  |
| AAVEUSDT | 22% | 6% | 0% | 14% |  |
| NEARUSDT | 22% | 6% | 0% | 14% |  |
| ETCUSDT | 22% | 7% | 0% | 17% |  |
| LINKUSDT | 21% | 7% | 0% | 15% |  |
| TIAUSDT | 21% | 6% | 0% | 14% |  |
| SUIUSDT | 21% | 6% | 0% | 16% |  |
| WIFUSDT | 21% | 7% | 0% | 18% |  |
| BCHUSDT | 21% | 5% | 0% | 17% |  |
| ATOMUSDT | 21% | 6% | 0% | 17% |  |
| APTUSDT | 20% | 6% | 0% | 15% |  |
| OPUSDT | 20% | 7% | 0% | 18% |  |
| INJUSDT | 19% | 6% | 0% | 15% |  |
| SOLUSDT | 18% | 6% | 0% | 17% |  |
| ETHUSDT | 18% | 7% | 0% | 16% |  |
| ARBUSDT | 18% | 6% | 0% | 15% |  |
| UNIUSDT | 16% | 6% | 0% | 15% |  |
| DOGEUSDT | 15% | 6% | 0% | 18% |  |
| 1000PEPEUSDT | 14% | 6% | 0% | 17% |  |
| FILUSDT | 12% | 5% | 0% | 18% |  |
