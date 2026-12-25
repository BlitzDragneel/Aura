# UpScout / DownScout (hourly candles, 24-hour horizon) — forward record

Updated 2026-12-25 11:01 UTC. Predictions so far: 4459; scored (horizon passed): 3888. Current models trained to 2026-12-01; historical rows may use earlier models. Every prediction is written before its outcome is known. Information only: no bot trades these.

| Scout | forward AUC | flagged calls | hit rate when flagged | base rate | paper P&L of flags after costs |
|---|---|---|---|---|---|
| UpScout | 0.652 | 45 | 17.8% | 9.7% | +40 bp/trade |
| DownScout | 0.621 | 92 | 7.6% | 17.9% | -148 bp/trade |

Skill is real only if forward AUC stays above 0.55 and flagged hit rates stay above the base rate over hundreds of scored calls (history: UpScout AUC 0.61, DownScout 0.57 in 2025–26).

## Latest call (2026-12-25T10:00 UTC)

| coin | P(up move 24h) | P(down move 24h) | P(trend turns up) | P(trend turns down) | flags |
|---|---|---|---|---|---|
| 1000PEPEUSDT | 29% | 7% | 0% | 17% | UP |
| BCHUSDT | 28% | 8% | 0% | 17% |  |
| AAVEUSDT | 28% | 10% | 0% | 19% |  |
| SEIUSDT | 27% | 6% | 0% | 16% |  |
| AVAXUSDT | 26% | 5% | 0% | 17% |  |
| DOTUSDT | 26% | 7% | 0% | 18% |  |
| XRPUSDT | 25% | 9% | 0% | 19% |  |
| BNBUSDT | 25% | 9% | 0% | 18% |  |
| ETCUSDT | 25% | 6% | 0% | 17% |  |
| ADAUSDT | 24% | 6% | 0% | 17% |  |
| XLMUSDT | 24% | 8% | 0% | 18% |  |
| ATOMUSDT | 24% | 5% | 0% | 15% |  |
| BTCUSDT | 24% | 9% | 0% | 19% |  |
| HBARUSDT | 24% | 6% | 0% | 17% |  |
| UNIUSDT | 24% | 7% | 0% | 17% |  |
| APTUSDT | 24% | 5% | 0% | 17% |  |
| ETHUSDT | 23% | 8% | 0% | 18% |  |
| LTCUSDT | 23% | 6% | 0% | 12% |  |
| SUIUSDT | 23% | 7% | 0% | 17% |  |
| OPUSDT | 23% | 5% | 0% | 15% |  |
| DOGEUSDT | 22% | 7% | 0% | 15% |  |
| SOLUSDT | 22% | 6% | 0% | 16% |  |
| LINKUSDT | 22% | 6% | 0% | 16% |  |
| NEARUSDT | 22% | 5% | 0% | 14% |  |
| INJUSDT | 22% | 6% | 0% | 13% |  |
| ARBUSDT | 21% | 5% | 0% | 16% |  |
| FILUSDT | 21% | 5% | 0% | 14% |  |
| WIFUSDT | 21% | 8% | 0% | 20% |  |
| TIAUSDT | 21% | 5% | 0% | 16% |  |
| TRXUSDT | 14% | 4% | 28% | 0% |  |
