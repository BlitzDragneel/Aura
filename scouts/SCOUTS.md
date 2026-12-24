# UpScout / DownScout (hourly candles, 24-hour horizon) — forward record

Updated 2026-12-24 10:33 UTC. Predictions so far: 3889; scored (horizon passed): 3770. Current models trained to 2026-12-01; historical rows may use earlier models. Every prediction is written before its outcome is known. Information only: no bot trades these.

| Scout | forward AUC | flagged calls | hit rate when flagged | base rate | paper P&L of flags after costs |
|---|---|---|---|---|---|
| UpScout | 0.658 | 45 | 17.8% | 9.1% | +40 bp/trade |
| DownScout | 0.630 | 92 | 7.6% | 18.5% | -148 bp/trade |

Skill is real only if forward AUC stays above 0.55 and flagged hit rates stay above the base rate over hundreds of scored calls (history: UpScout AUC 0.61, DownScout 0.57 in 2025–26).

## Latest call (2026-12-24T09:00 UTC)

| coin | P(up move 24h) | P(down move 24h) | P(trend turns up) | P(trend turns down) | flags |
|---|---|---|---|---|---|
| INJUSDT | 21% | 18% | 0% | 31% |  |
| HBARUSDT | 20% | 16% | 0% | 27% |  |
| AVAXUSDT | 19% | 17% | 0% | 30% |  |
| AAVEUSDT | 18% | 18% | 0% | 31% |  |
| BNBUSDT | 18% | 21% | 0% | 29% |  |
| TRXUSDT | 17% | 16% | 0% | 24% |  |
| ADAUSDT | 17% | 18% | 0% | 31% |  |
| UNIUSDT | 17% | 18% | 0% | 31% |  |
| TIAUSDT | 16% | 16% | 0% | 33% |  |
| ARBUSDT | 16% | 17% | 0% | 30% |  |
| LTCUSDT | 16% | 15% | 0% | 30% |  |
| SEIUSDT | 16% | 18% | 0% | 33% |  |
| XRPUSDT | 16% | 17% | 0% | 30% |  |
| DOTUSDT | 16% | 16% | 0% | 30% |  |
| OPUSDT | 16% | 19% | 0% | 32% |  |
| ETCUSDT | 15% | 21% | 0% | 31% |  |
| APTUSDT | 15% | 17% | 0% | 30% |  |
| XLMUSDT | 15% | 16% | 0% | 29% |  |
| BTCUSDT | 15% | 19% | 0% | 30% |  |
| ATOMUSDT | 15% | 18% | 24% | 0% |  |
| LINKUSDT | 14% | 19% | 0% | 34% |  |
| ETHUSDT | 14% | 19% | 0% | 30% |  |
| SOLUSDT | 14% | 19% | 0% | 31% |  |
| BCHUSDT | 14% | 15% | 0% | 30% |  |
| SUIUSDT | 13% | 17% | 0% | 32% |  |
| NEARUSDT | 13% | 13% | 0% | 29% |  |
| DOGEUSDT | 12% | 21% | 0% | 33% |  |
| WIFUSDT | 12% | 20% | 0% | 36% |  |
| 1000PEPEUSDT | 8% | 14% | 0% | 30% |  |
| FILUSDT | 7% | 14% | 0% | 36% |  |
