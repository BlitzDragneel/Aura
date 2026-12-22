# UpScout / DownScout (hourly candles, 24-hour horizon) — forward record

Updated 2026-12-22 21:58 UTC. Predictions so far: 3713; scored (horizon passed): 3596. Current models trained to 2026-12-01; historical rows may use earlier models. Every prediction is written before its outcome is known. Information only: no bot trades these.

| Scout | forward AUC | flagged calls | hit rate when flagged | base rate | paper P&L of flags after costs |
|---|---|---|---|---|---|
| UpScout | 0.669 | 45 | 17.8% | 8.8% | +40 bp/trade |
| DownScout | 0.632 | 92 | 7.6% | 19.4% | -148 bp/trade |

Skill is real only if forward AUC stays above 0.55 and flagged hit rates stay above the base rate over hundreds of scored calls (history: UpScout AUC 0.61, DownScout 0.57 in 2025–26).

## Latest call (2026-12-22T20:00 UTC)

| coin | P(up move 24h) | P(down move 24h) | P(trend turns up) | P(trend turns down) | flags |
|---|---|---|---|---|---|
| TRXUSDT | 22% | 17% | 0% | 28% |  |
| DOGEUSDT | 21% | 20% | 0% | 30% |  |
| SEIUSDT | 21% | 18% | 0% | 30% |  |
| SOLUSDT | 20% | 17% | 0% | 31% |  |
| NEARUSDT | 19% | 17% | 34% | 0% |  |
| BTCUSDT | 19% | 15% | 0% | 30% |  |
| BNBUSDT | 19% | 18% | 0% | 31% |  |
| XRPUSDT | 19% | 16% | 33% | 0% |  |
| XLMUSDT | 19% | 15% | 0% | 29% |  |
| OPUSDT | 18% | 15% | 0% | 30% |  |
| ATOMUSDT | 18% | 19% | 0% | 34% |  |
| ETCUSDT | 18% | 17% | 0% | 30% |  |
| BCHUSDT | 17% | 16% | 28% | 0% |  |
| HBARUSDT | 17% | 17% | 33% | 0% |  |
| ETHUSDT | 17% | 17% | 0% | 30% |  |
| LINKUSDT | 16% | 19% | 0% | 33% |  |
| ADAUSDT | 16% | 17% | 31% | 0% |  |
| INJUSDT | 16% | 17% | 26% | 0% |  |
| AAVEUSDT | 16% | 17% | 31% | 0% |  |
| AVAXUSDT | 16% | 19% | 36% | 0% |  |
| DOTUSDT | 15% | 19% | 31% | 0% |  |
| LTCUSDT | 15% | 18% | 0% | 31% |  |
| SUIUSDT | 15% | 16% | 31% | 0% |  |
| TIAUSDT | 14% | 17% | 0% | 33% |  |
| FILUSDT | 14% | 19% | 24% | 0% |  |
| UNIUSDT | 14% | 18% | 25% | 0% |  |
| APTUSDT | 14% | 18% | 26% | 0% |  |
| ARBUSDT | 12% | 16% | 27% | 0% |  |
| WIFUSDT | 12% | 17% | 29% | 0% |  |
