# UpScout / DownScout (hourly candles, 24-hour horizon) — forward record

Updated 2026-12-25 07:01 UTC. Predictions so far: 4339; scored (horizon passed): 3858. Current models trained to 2026-12-01; historical rows may use earlier models. Every prediction is written before its outcome is known. Information only: no bot trades these.

| Scout | forward AUC | flagged calls | hit rate when flagged | base rate | paper P&L of flags after costs |
|---|---|---|---|---|---|
| UpScout | 0.652 | 45 | 17.8% | 9.7% | +40 bp/trade |
| DownScout | 0.624 | 92 | 7.6% | 18.1% | -148 bp/trade |

Skill is real only if forward AUC stays above 0.55 and flagged hit rates stay above the base rate over hundreds of scored calls (history: UpScout AUC 0.61, DownScout 0.57 in 2025–26).

## Latest call (2026-12-25T06:00 UTC)

| coin | P(up move 24h) | P(down move 24h) | P(trend turns up) | P(trend turns down) | flags |
|---|---|---|---|---|---|
| BCHUSDT | 28% | 7% | 24% | 0% |  |
| LTCUSDT | 26% | 5% | 0% | 13% |  |
| DOTUSDT | 25% | 6% | 28% | 0% |  |
| SEIUSDT | 23% | 6% | 24% | 0% |  |
| ADAUSDT | 23% | 7% | 21% | 0% |  |
| XLMUSDT | 23% | 7% | 0% | 17% |  |
| XRPUSDT | 22% | 8% | 0% | 19% |  |
| ATOMUSDT | 22% | 6% | 0% | 17% |  |
| AAVEUSDT | 21% | 6% | 25% | 0% |  |
| AVAXUSDT | 21% | 6% | 26% | 0% |  |
| INJUSDT | 21% | 5% | 32% | 0% |  |
| SUIUSDT | 21% | 6% | 0% | 18% |  |
| 1000PEPEUSDT | 20% | 5% | 25% | 0% |  |
| HBARUSDT | 20% | 7% | 0% | 17% |  |
| LINKUSDT | 20% | 6% | 25% | 0% |  |
| TIAUSDT | 19% | 5% | 27% | 0% |  |
| BNBUSDT | 19% | 7% | 0% | 18% |  |
| NEARUSDT | 19% | 5% | 0% | 14% |  |
| BTCUSDT | 19% | 8% | 0% | 18% |  |
| ARBUSDT | 19% | 5% | 28% | 0% |  |
| ETHUSDT | 19% | 6% | 25% | 0% |  |
| ETCUSDT | 19% | 6% | 30% | 0% |  |
| APTUSDT | 19% | 5% | 29% | 0% |  |
| FILUSDT | 18% | 5% | 26% | 0% |  |
| UNIUSDT | 18% | 6% | 0% | 15% |  |
| OPUSDT | 18% | 5% | 30% | 0% |  |
| SOLUSDT | 18% | 7% | 0% | 16% |  |
| DOGEUSDT | 18% | 6% | 23% | 0% |  |
| TRXUSDT | 17% | 4% | 28% | 0% |  |
| WIFUSDT | 17% | 6% | 26% | 0% |  |
