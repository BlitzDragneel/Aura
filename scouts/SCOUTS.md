# UpScout / DownScout (hourly candles, 24-hour horizon) — forward record

Updated 2026-12-25 08:01 UTC. Predictions so far: 4369; scored (horizon passed): 3858. Current models trained to 2026-12-01; historical rows may use earlier models. Every prediction is written before its outcome is known. Information only: no bot trades these.

| Scout | forward AUC | flagged calls | hit rate when flagged | base rate | paper P&L of flags after costs |
|---|---|---|---|---|---|
| UpScout | 0.652 | 45 | 17.8% | 9.7% | +40 bp/trade |
| DownScout | 0.624 | 92 | 7.6% | 18.1% | -148 bp/trade |

Skill is real only if forward AUC stays above 0.55 and flagged hit rates stay above the base rate over hundreds of scored calls (history: UpScout AUC 0.61, DownScout 0.57 in 2025–26).

## Latest call (2026-12-25T07:00 UTC)

| coin | P(up move 24h) | P(down move 24h) | P(trend turns up) | P(trend turns down) | flags |
|---|---|---|---|---|---|
| LTCUSDT | 29% | 5% | 0% | 15% | UP |
| SEIUSDT | 27% | 7% | 0% | 20% |  |
| BCHUSDT | 27% | 8% | 0% | 20% |  |
| DOTUSDT | 25% | 7% | 26% | 0% |  |
| AAVEUSDT | 25% | 10% | 0% | 23% |  |
| ADAUSDT | 25% | 7% | 0% | 20% |  |
| XRPUSDT | 25% | 10% | 0% | 21% |  |
| AVAXUSDT | 24% | 8% | 25% | 0% |  |
| XLMUSDT | 24% | 9% | 0% | 20% |  |
| ATOMUSDT | 24% | 7% | 0% | 20% |  |
| SUIUSDT | 23% | 7% | 0% | 21% |  |
| HBARUSDT | 23% | 7% | 0% | 19% |  |
| 1000PEPEUSDT | 23% | 6% | 21% | 0% |  |
| BTCUSDT | 23% | 11% | 0% | 21% |  |
| LINKUSDT | 23% | 6% | 0% | 18% |  |
| INJUSDT | 23% | 6% | 31% | 0% |  |
| BNBUSDT | 22% | 8% | 0% | 20% |  |
| APTUSDT | 22% | 7% | 27% | 0% |  |
| OPUSDT | 22% | 7% | 27% | 0% |  |
| ETHUSDT | 22% | 7% | 0% | 20% |  |
| ETCUSDT | 21% | 7% | 26% | 0% |  |
| SOLUSDT | 21% | 8% | 0% | 20% |  |
| FILUSDT | 21% | 6% | 26% | 0% |  |
| TIAUSDT | 21% | 6% | 23% | 0% |  |
| UNIUSDT | 21% | 7% | 0% | 18% |  |
| DOGEUSDT | 20% | 8% | 22% | 0% |  |
| WIFUSDT | 20% | 8% | 24% | 0% |  |
| NEARUSDT | 19% | 7% | 0% | 18% |  |
| ARBUSDT | 19% | 6% | 27% | 0% |  |
| TRXUSDT | 19% | 4% | 32% | 0% |  |
