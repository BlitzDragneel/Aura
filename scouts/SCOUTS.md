# UpScout / DownScout (hourly candles, 24-hour horizon) — forward record

Updated 2026-12-25 00:01 UTC. Predictions so far: 4129; scored (horizon passed): 3828. Current models trained to 2026-12-01; historical rows may use earlier models. Every prediction is written before its outcome is known. Information only: no bot trades these.

| Scout | forward AUC | flagged calls | hit rate when flagged | base rate | paper P&L of flags after costs |
|---|---|---|---|---|---|
| UpScout | 0.652 | 45 | 17.8% | 9.7% | +40 bp/trade |
| DownScout | 0.627 | 92 | 7.6% | 18.2% | -148 bp/trade |

Skill is real only if forward AUC stays above 0.55 and flagged hit rates stay above the base rate over hundreds of scored calls (history: UpScout AUC 0.61, DownScout 0.57 in 2025–26).

## Latest call (2026-12-24T23:00 UTC)

| coin | P(up move 24h) | P(down move 24h) | P(trend turns up) | P(trend turns down) | flags |
|---|---|---|---|---|---|
| TRXUSDT | 26% | 10% | 0% | 22% |  |
| SEIUSDT | 23% | 10% | 26% | 0% |  |
| DOTUSDT | 23% | 8% | 30% | 0% |  |
| HBARUSDT | 22% | 11% | 0% | 20% |  |
| XLMUSDT | 22% | 11% | 0% | 21% |  |
| ADAUSDT | 22% | 9% | 28% | 0% |  |
| XRPUSDT | 21% | 10% | 0% | 22% |  |
| LTCUSDT | 20% | 9% | 22% | 0% |  |
| BNBUSDT | 20% | 13% | 28% | 0% |  |
| BCHUSDT | 19% | 9% | 22% | 0% |  |
| AVAXUSDT | 19% | 11% | 0% | 25% |  |
| AAVEUSDT | 18% | 9% | 25% | 0% |  |
| LINKUSDT | 18% | 10% | 0% | 24% |  |
| BTCUSDT | 17% | 11% | 0% | 22% |  |
| SOLUSDT | 17% | 10% | 0% | 22% |  |
| ATOMUSDT | 17% | 8% | 23% | 0% |  |
| TIAUSDT | 17% | 8% | 27% | 0% |  |
| SUIUSDT | 17% | 10% | 27% | 0% |  |
| OPUSDT | 17% | 9% | 25% | 0% |  |
| INJUSDT | 17% | 8% | 24% | 0% |  |
| ETCUSDT | 17% | 9% | 25% | 0% |  |
| NEARUSDT | 17% | 8% | 26% | 0% |  |
| ETHUSDT | 16% | 10% | 27% | 0% |  |
| APTUSDT | 16% | 9% | 24% | 0% |  |
| WIFUSDT | 16% | 9% | 0% | 23% |  |
| DOGEUSDT | 15% | 9% | 25% | 0% |  |
| ARBUSDT | 15% | 8% | 24% | 0% |  |
| 1000PEPEUSDT | 15% | 8% | 24% | 0% |  |
| UNIUSDT | 14% | 9% | 26% | 0% |  |
| FILUSDT | 13% | 9% | 24% | 0% |  |
