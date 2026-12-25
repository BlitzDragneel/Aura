# UpScout / DownScout (hourly candles, 24-hour horizon) — forward record

Updated 2026-12-25 12:01 UTC. Predictions so far: 4489; scored (horizon passed): 3888. Current models trained to 2026-12-01; historical rows may use earlier models. Every prediction is written before its outcome is known. Information only: no bot trades these.

| Scout | forward AUC | flagged calls | hit rate when flagged | base rate | paper P&L of flags after costs |
|---|---|---|---|---|---|
| UpScout | 0.652 | 45 | 17.8% | 9.7% | +40 bp/trade |
| DownScout | 0.621 | 92 | 7.6% | 17.9% | -148 bp/trade |

Skill is real only if forward AUC stays above 0.55 and flagged hit rates stay above the base rate over hundreds of scored calls (history: UpScout AUC 0.61, DownScout 0.57 in 2025–26).

## Latest call (2026-12-25T11:00 UTC)

| coin | P(up move 24h) | P(down move 24h) | P(trend turns up) | P(trend turns down) | flags |
|---|---|---|---|---|---|
| 1000PEPEUSDT | 28% | 7% | 0% | 17% |  |
| AVAXUSDT | 26% | 6% | 0% | 17% |  |
| AAVEUSDT | 25% | 9% | 0% | 19% |  |
| BCHUSDT | 25% | 6% | 0% | 16% |  |
| SEIUSDT | 25% | 7% | 0% | 16% |  |
| XLMUSDT | 24% | 6% | 0% | 16% |  |
| ADAUSDT | 24% | 7% | 0% | 17% |  |
| ATOMUSDT | 24% | 6% | 0% | 16% |  |
| XRPUSDT | 23% | 9% | 0% | 19% |  |
| APTUSDT | 23% | 5% | 0% | 15% |  |
| LTCUSDT | 23% | 5% | 0% | 12% |  |
| DOTUSDT | 23% | 6% | 0% | 18% |  |
| OPUSDT | 23% | 5% | 0% | 16% |  |
| ETCUSDT | 23% | 6% | 0% | 16% |  |
| BTCUSDT | 23% | 9% | 0% | 19% |  |
| BNBUSDT | 23% | 7% | 0% | 17% |  |
| HBARUSDT | 22% | 6% | 0% | 18% |  |
| ETHUSDT | 22% | 7% | 0% | 17% |  |
| UNIUSDT | 22% | 6% | 0% | 16% |  |
| LINKUSDT | 21% | 6% | 0% | 15% |  |
| DOGEUSDT | 21% | 6% | 0% | 15% |  |
| FILUSDT | 21% | 5% | 0% | 13% |  |
| SUIUSDT | 21% | 6% | 0% | 17% |  |
| SOLUSDT | 21% | 6% | 0% | 16% |  |
| TIAUSDT | 20% | 6% | 0% | 16% |  |
| NEARUSDT | 20% | 5% | 0% | 14% |  |
| WIFUSDT | 20% | 7% | 0% | 18% |  |
| ARBUSDT | 19% | 5% | 0% | 14% |  |
| INJUSDT | 19% | 6% | 0% | 14% |  |
| TRXUSDT | 13% | 4% | 27% | 0% |  |
