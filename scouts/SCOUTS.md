# UpScout / DownScout (hourly candles, 24-hour horizon) — forward record

Updated 2026-12-07 21:55 UTC. Predictions so far: 2524; scored (horizon passed): 2436. Models trained to 2026-12-01. Every prediction is written before its outcome is known. Information only: no bot trades these.

| Scout | forward AUC | flagged calls | hit rate when flagged | base rate | paper P&L of flags after costs |
|---|---|---|---|---|---|
| UpScout | 0.636 | 42 | 16.7% | 6.9% | +32 bp/trade |
| DownScout | 0.623 | 78 | 9.0% | 22.5% | -83 bp/trade |

Skill is real only if forward AUC stays above 0.55 and flagged hit rates stay above the base rate over hundreds of scored calls (history: UpScout AUC 0.61, DownScout 0.57 in 2025–26).

## Latest call (2026-12-07T20:00 UTC)

| coin | P(up move 24h) | P(down move 24h) | P(trend turns up) | P(trend turns down) | flags |
|---|---|---|---|---|---|
| LINKUSDT | 8% | 17% | 21% | 0% |  |
| SOLUSDT | 7% | 16% | 25% | 0% |  |
| BNBUSDT | 7% | 16% | 21% | 0% |  |
| XLMUSDT | 6% | 23% | 0% | 38% |  |
| OPUSDT | 6% | 9% | 18% | 0% |  |
| LTCUSDT | 6% | 12% | 16% | 0% |  |
| XRPUSDT | 6% | 24% | 0% | 30% |  |
| ATOMUSDT | 6% | 15% | 17% | 0% |  |
| TRXUSDT | 6% | 11% | 0% | 25% |  |
| ETHUSDT | 6% | 17% | 17% | 0% |  |
| WIFUSDT | 6% | 10% | 17% | 0% |  |
| BCHUSDT | 5% | 18% | 0% | 44% | TURN↓ |
| ARBUSDT | 5% | 8% | 20% | 0% |  |
| AVAXUSDT | 5% | 16% | 16% | 0% |  |
| ETCUSDT | 5% | 17% | 15% | 0% |  |
| HBARUSDT | 5% | 10% | 13% | 0% |  |
| DOGEUSDT | 5% | 13% | 16% | 0% |  |
| BTCUSDT | 5% | 14% | 18% | 0% |  |
| APTUSDT | 5% | 9% | 15% | 0% |  |
| SUIUSDT | 5% | 12% | 15% | 0% |  |
| FILUSDT | 5% | 6% | 16% | 0% |  |
| UNIUSDT | 5% | 8% | 14% | 0% |  |
| NEARUSDT | 5% | 9% | 20% | 0% |  |
| INJUSDT | 5% | 6% | 18% | 0% |  |
| SEIUSDT | 5% | 11% | 16% | 0% |  |
| TIAUSDT | 5% | 5% | 16% | 0% |  |
| ADAUSDT | 4% | 14% | 13% | 0% |  |
| AAVEUSDT | 4% | 13% | 12% | 0% |  |
| DOTUSDT | 4% | 7% | 18% | 0% |  |
