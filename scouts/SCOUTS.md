# UpScout / DownScout (hourly candles, 24-hour horizon) — forward record

Updated 2026-12-27 09:01 UTC. Predictions so far: 5839; scored (horizon passed): 5118. Current models trained to 2026-12-01; historical rows may use earlier models. Every prediction is written before its outcome is known. Information only: no bot trades these.

| Scout | forward AUC | flagged calls | hit rate when flagged | base rate | paper P&L of flags after costs |
|---|---|---|---|---|---|
| UpScout | 0.577 | 53 | 15.1% | 7.4% | +3 bp/trade |
| DownScout | 0.635 | 92 | 7.6% | 15.6% | -148 bp/trade |

Skill is real only if forward AUC stays above 0.55 and flagged hit rates stay above the base rate over hundreds of scored calls (history: UpScout AUC 0.61, DownScout 0.57 in 2025–26).

## Latest call (2026-12-27T08:00 UTC)

| coin | P(up move 24h) | P(down move 24h) | P(trend turns up) | P(trend turns down) | flags |
|---|---|---|---|---|---|
| XRPUSDT | 24% | 16% | 31% | 0% |  |
| BNBUSDT | 23% | 19% | 0% | 36% |  |
| UNIUSDT | 21% | 17% | 0% | 33% |  |
| BTCUSDT | 21% | 19% | 28% | 0% |  |
| ETHUSDT | 20% | 17% | 0% | 40% | TURN↓ |
| SOLUSDT | 18% | 18% | 26% | 0% |  |
| BCHUSDT | 18% | 16% | 0% | 35% |  |
| LINKUSDT | 17% | 19% | 26% | 0% |  |
| AAVEUSDT | 17% | 15% | 0% | 36% |  |
| TRXUSDT | 17% | 17% | 0% | 29% |  |
| HBARUSDT | 16% | 14% | 24% | 0% |  |
| XLMUSDT | 16% | 24% | 23% | 0% |  |
| INJUSDT | 14% | 16% | 0% | 35% |  |
| LTCUSDT | 14% | 19% | 28% | 0% |  |
| TIAUSDT | 14% | 17% | 22% | 0% |  |
| 1000PEPEUSDT | 13% | 19% | 22% | 0% |  |
| SEIUSDT | 12% | 18% | 23% | 0% |  |
| SUIUSDT | 12% | 18% | 22% | 0% |  |
| OPUSDT | 12% | 21% | 25% | 0% |  |
| FILUSDT | 11% | 18% | 24% | 0% |  |
| ETCUSDT | 11% | 21% | 24% | 0% |  |
| DOGEUSDT | 11% | 20% | 23% | 0% |  |
| ATOMUSDT | 11% | 14% | 22% | 0% |  |
| NEARUSDT | 11% | 15% | 0% | 26% |  |
| ADAUSDT | 11% | 17% | 23% | 0% |  |
| APTUSDT | 10% | 18% | 23% | 0% |  |
| WIFUSDT | 9% | 20% | 21% | 0% |  |
| AVAXUSDT | 9% | 18% | 0% | 28% |  |
| DOTUSDT | 9% | 19% | 20% | 0% |  |
| ARBUSDT | 8% | 18% | 23% | 0% |  |
