# UpScout / DownScout (hourly candles, 24-hour horizon) — forward record

Updated 2026-12-20 06:21 UTC. Predictions so far: 3423; scored (horizon passed): 3248. Models trained to 2026-12-01. Every prediction is written before its outcome is known. Information only: no bot trades these.

| Scout | forward AUC | flagged calls | hit rate when flagged | base rate | paper P&L of flags after costs |
|---|---|---|---|---|---|
| UpScout | 0.685 | 44 | 18.2% | 9.7% | +44 bp/trade |
| DownScout | 0.618 | 92 | 7.6% | 18.1% | -148 bp/trade |

Skill is real only if forward AUC stays above 0.55 and flagged hit rates stay above the base rate over hundreds of scored calls (history: UpScout AUC 0.61, DownScout 0.57 in 2025–26).

## Latest call (2026-12-20T05:00 UTC)

| coin | P(up move 24h) | P(down move 24h) | P(trend turns up) | P(trend turns down) | flags |
|---|---|---|---|---|---|
| TRXUSDT | 29% | 18% | 31% | 0% | UP |
| ADAUSDT | 21% | 16% | 36% | 0% |  |
| HBARUSDT | 21% | 19% | 36% | 0% |  |
| LINKUSDT | 20% | 17% | 37% | 0% |  |
| SOLUSDT | 19% | 16% | 35% | 0% |  |
| SEIUSDT | 19% | 17% | 31% | 0% |  |
| SUIUSDT | 19% | 18% | 31% | 0% |  |
| ATOMUSDT | 18% | 21% | 36% | 0% |  |
| BNBUSDT | 18% | 16% | 37% | 0% |  |
| XRPUSDT | 18% | 16% | 36% | 0% |  |
| DOTUSDT | 18% | 15% | 0% | 27% |  |
| BCHUSDT | 18% | 17% | 32% | 0% |  |
| DOGEUSDT | 17% | 17% | 32% | 0% |  |
| APTUSDT | 17% | 15% | 30% | 0% |  |
| AVAXUSDT | 17% | 16% | 33% | 0% |  |
| BTCUSDT | 17% | 15% | 35% | 0% |  |
| XLMUSDT | 17% | 17% | 31% | 0% |  |
| ETHUSDT | 16% | 16% | 27% | 0% |  |
| INJUSDT | 16% | 17% | 0% | 24% |  |
| LTCUSDT | 16% | 14% | 34% | 0% |  |
| TIAUSDT | 16% | 15% | 29% | 0% |  |
| AAVEUSDT | 16% | 16% | 27% | 0% |  |
| ARBUSDT | 16% | 20% | 0% | 29% |  |
| UNIUSDT | 15% | 17% | 0% | 24% |  |
| WIFUSDT | 14% | 16% | 31% | 0% |  |
| NEARUSDT | 13% | 13% | 0% | 23% |  |
| ETCUSDT | 13% | 15% | 28% | 0% |  |
| FILUSDT | 11% | 11% | 24% | 0% |  |
| OPUSDT | 10% | 13% | 22% | 0% |  |
