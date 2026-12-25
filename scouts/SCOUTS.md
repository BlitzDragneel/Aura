# UpScout / DownScout (hourly candles, 24-hour horizon) — forward record

Updated 2026-12-25 09:01 UTC. Predictions so far: 4399; scored (horizon passed): 3858. Current models trained to 2026-12-01; historical rows may use earlier models. Every prediction is written before its outcome is known. Information only: no bot trades these.

| Scout | forward AUC | flagged calls | hit rate when flagged | base rate | paper P&L of flags after costs |
|---|---|---|---|---|---|
| UpScout | 0.652 | 45 | 17.8% | 9.7% | +40 bp/trade |
| DownScout | 0.624 | 92 | 7.6% | 18.1% | -148 bp/trade |

Skill is real only if forward AUC stays above 0.55 and flagged hit rates stay above the base rate over hundreds of scored calls (history: UpScout AUC 0.61, DownScout 0.57 in 2025–26).

## Latest call (2026-12-25T08:00 UTC)

| coin | P(up move 24h) | P(down move 24h) | P(trend turns up) | P(trend turns down) | flags |
|---|---|---|---|---|---|
| LTCUSDT | 30% | 5% | 0% | 14% | UP |
| BCHUSDT | 29% | 7% | 0% | 18% | UP |
| SEIUSDT | 27% | 7% | 0% | 19% |  |
| AAVEUSDT | 26% | 9% | 0% | 21% |  |
| DOTUSDT | 25% | 6% | 0% | 19% |  |
| AVAXUSDT | 25% | 5% | 0% | 20% |  |
| ADAUSDT | 25% | 7% | 0% | 19% |  |
| XLMUSDT | 24% | 8% | 0% | 19% |  |
| ETCUSDT | 24% | 6% | 0% | 19% |  |
| XRPUSDT | 24% | 8% | 0% | 20% |  |
| BTCUSDT | 24% | 9% | 0% | 21% |  |
| ARBUSDT | 24% | 5% | 0% | 15% |  |
| OPUSDT | 24% | 5% | 21% | 0% |  |
| UNIUSDT | 23% | 6% | 0% | 17% |  |
| BNBUSDT | 23% | 8% | 0% | 19% |  |
| APTUSDT | 23% | 6% | 21% | 0% |  |
| LINKUSDT | 23% | 7% | 0% | 18% |  |
| ATOMUSDT | 23% | 7% | 0% | 19% |  |
| HBARUSDT | 23% | 6% | 0% | 18% |  |
| ETHUSDT | 22% | 8% | 0% | 18% |  |
| 1000PEPEUSDT | 22% | 6% | 0% | 16% |  |
| FILUSDT | 22% | 5% | 0% | 18% |  |
| INJUSDT | 22% | 6% | 31% | 0% |  |
| SUIUSDT | 22% | 7% | 0% | 19% |  |
| DOGEUSDT | 21% | 6% | 0% | 17% |  |
| SOLUSDT | 21% | 6% | 0% | 18% |  |
| TIAUSDT | 21% | 7% | 0% | 17% |  |
| TRXUSDT | 20% | 4% | 30% | 0% |  |
| WIFUSDT | 20% | 8% | 0% | 23% |  |
| NEARUSDT | 19% | 6% | 0% | 17% |  |
