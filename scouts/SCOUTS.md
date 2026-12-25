# UpScout / DownScout (hourly candles, 24-hour horizon) — forward record

Updated 2026-12-25 10:01 UTC. Predictions so far: 4429; scored (horizon passed): 3888. Current models trained to 2026-12-01; historical rows may use earlier models. Every prediction is written before its outcome is known. Information only: no bot trades these.

| Scout | forward AUC | flagged calls | hit rate when flagged | base rate | paper P&L of flags after costs |
|---|---|---|---|---|---|
| UpScout | 0.652 | 45 | 17.8% | 9.7% | +40 bp/trade |
| DownScout | 0.621 | 92 | 7.6% | 17.9% | -148 bp/trade |

Skill is real only if forward AUC stays above 0.55 and flagged hit rates stay above the base rate over hundreds of scored calls (history: UpScout AUC 0.61, DownScout 0.57 in 2025–26).

## Latest call (2026-12-25T09:00 UTC)

| coin | P(up move 24h) | P(down move 24h) | P(trend turns up) | P(trend turns down) | flags |
|---|---|---|---|---|---|
| BCHUSDT | 29% | 7% | 0% | 16% | UP |
| LTCUSDT | 26% | 5% | 0% | 12% |  |
| SEIUSDT | 26% | 7% | 0% | 17% |  |
| AVAXUSDT | 26% | 6% | 0% | 17% |  |
| AAVEUSDT | 25% | 6% | 0% | 17% |  |
| DOTUSDT | 25% | 7% | 0% | 17% |  |
| XLMUSDT | 24% | 7% | 0% | 17% |  |
| 1000PEPEUSDT | 24% | 5% | 0% | 13% |  |
| HBARUSDT | 24% | 6% | 0% | 16% |  |
| XRPUSDT | 24% | 8% | 0% | 18% |  |
| BTCUSDT | 24% | 9% | 0% | 19% |  |
| INJUSDT | 24% | 5% | 23% | 0% |  |
| APTUSDT | 24% | 5% | 0% | 15% |  |
| ADAUSDT | 23% | 7% | 0% | 17% |  |
| ETCUSDT | 23% | 5% | 0% | 14% |  |
| ARBUSDT | 23% | 5% | 0% | 12% |  |
| BNBUSDT | 23% | 8% | 0% | 17% |  |
| OPUSDT | 23% | 4% | 0% | 14% |  |
| ATOMUSDT | 23% | 5% | 0% | 16% |  |
| UNIUSDT | 23% | 6% | 0% | 16% |  |
| SUIUSDT | 22% | 7% | 0% | 17% |  |
| ETHUSDT | 22% | 7% | 0% | 16% |  |
| DOGEUSDT | 22% | 5% | 0% | 14% |  |
| SOLUSDT | 21% | 6% | 0% | 16% |  |
| LINKUSDT | 21% | 5% | 0% | 13% |  |
| TIAUSDT | 21% | 6% | 0% | 16% |  |
| WIFUSDT | 21% | 6% | 0% | 18% |  |
| FILUSDT | 20% | 5% | 0% | 14% |  |
| NEARUSDT | 20% | 4% | 0% | 14% |  |
| TRXUSDT | 15% | 4% | 27% | 0% |  |
