# Fast scouts (15-minute candles, 4-hour horizon) — forward record

Updated 2026-12-20 21:25 UTC. Predictions so far: 3683; scored (horizon passed): 3625. Models trained to 2026-11-03. Every prediction is written before its outcome is known. Information only: no bot trades these.

| Scout | forward AUC | flagged calls | hit rate when flagged | base rate | paper P&L of flags after costs |
|---|---|---|---|---|---|
| UpScout | 0.677 | 59 | 64.4% | 12.8% | +210 bp/trade |
| DownScout | 0.614 | 69 | 18.8% | 15.4% | -108 bp/trade |

Skill is real only if forward AUC stays above 0.55 and flagged hit rates stay above the base rate over hundreds of scored calls (history: UpScout AUC 0.61, DownScout 0.57 in 2025–26).

## Latest call (2026-12-20T21:00 UTC)

| coin | P(up move 4h) | P(down move 4h) | P(trend turns up) | P(trend turns down) | flags |
|---|---|---|---|---|---|
| TRXUSDT | 29% | 28% | 0% | 37% | UP DOWN |
| OPUSDT | 27% | 29% | 42% | 0% | UP DOWN TURN↑ |
| ETCUSDT | 20% | 25% | 30% | 0% | DOWN |
| ATOMUSDT | 20% | 28% | 35% | 0% | DOWN |
| TIAUSDT | 19% | 24% | 31% | 0% |  |
| HBARUSDT | 18% | 24% | 0% | 34% |  |
| BNBUSDT | 16% | 25% | 0% | 37% |  |
| ARBUSDT | 16% | 19% | 30% | 0% |  |
| FILUSDT | 16% | 22% | 30% | 0% |  |
| WIFUSDT | 16% | 28% | 33% | 0% | DOWN |
| DOGEUSDT | 16% | 24% | 29% | 0% |  |
| NEARUSDT | 16% | 27% | 0% | 36% | DOWN |
| INJUSDT | 16% | 28% | 30% | 0% | DOWN |
| DOTUSDT | 15% | 24% | 28% | 0% |  |
| APTUSDT | 15% | 23% | 0% | 33% |  |
| AAVEUSDT | 15% | 28% | 0% | 38% | DOWN TURN↓ |
| LINKUSDT | 15% | 27% | 0% | 40% | DOWN TURN↓ |
| XRPUSDT | 15% | 31% | 28% | 0% | DOWN |
| BTCUSDT | 15% | 28% | 24% | 0% | DOWN |
| AVAXUSDT | 14% | 29% | 0% | 36% | DOWN |
| SOLUSDT | 14% | 22% | 0% | 35% |  |
| SEIUSDT | 14% | 27% | 29% | 0% | DOWN |
| ADAUSDT | 14% | 26% | 0% | 40% | DOWN TURN↓ |
| SUIUSDT | 14% | 26% | 28% | 0% | DOWN |
| ETHUSDT | 14% | 25% | 0% | 35% |  |
| XLMUSDT | 14% | 32% | 27% | 0% | DOWN |
| LTCUSDT | 13% | 22% | 27% | 0% |  |
| BCHUSDT | 12% | 31% | 26% | 0% | DOWN |
| UNIUSDT | 11% | 17% | 24% | 0% |  |
