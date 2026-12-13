# Fast scouts (15-minute candles, 4-hour horizon) — forward record

Updated 2026-12-13 23:03 UTC. Predictions so far: 2958; scored (horizon passed): 2929. Models trained to 2026-11-03. Every prediction is written before its outcome is known. Information only: no bot trades these.

| Scout | forward AUC | flagged calls | hit rate when flagged | base rate | paper P&L of flags after costs |
|---|---|---|---|---|---|
| UpScout | 0.703 | 54 | 68.5% | 11.5% | +224 bp/trade |
| DownScout | 0.624 | 46 | 28.3% | 17.2% | -105 bp/trade |

Skill is real only if forward AUC stays above 0.55 and flagged hit rates stay above the base rate over hundreds of scored calls (history: UpScout AUC 0.61, DownScout 0.57 in 2025–26).

## Latest call (2026-12-13T22:45 UTC)

| coin | P(up move 4h) | P(down move 4h) | P(trend turns up) | P(trend turns down) | flags |
|---|---|---|---|---|---|
| DOTUSDT | 30% | 23% | 0% | 38% | UP |
| BNBUSDT | 25% | 31% | 29% | 0% | UP DOWN |
| ETHUSDT | 25% | 32% | 31% | 0% | UP DOWN |
| DOGEUSDT | 25% | 31% | 31% | 0% | UP DOWN |
| BCHUSDT | 23% | 30% | 32% | 0% | DOWN |
| TRXUSDT | 23% | 33% | 32% | 0% | DOWN |
| FILUSDT | 22% | 31% | 0% | 40% | DOWN TURN↓ |
| UNIUSDT | 22% | 25% | 0% | 40% | TURN↓ |
| AVAXUSDT | 22% | 31% | 29% | 0% | DOWN |
| ATOMUSDT | 21% | 30% | 33% | 0% | DOWN |
| XLMUSDT | 20% | 27% | 30% | 0% | DOWN |
| XRPUSDT | 19% | 32% | 30% | 0% | DOWN |
| SUIUSDT | 19% | 34% | 31% | 0% | DOWN |
| OPUSDT | 18% | 31% | 29% | 0% | DOWN |
| LINKUSDT | 18% | 34% | 29% | 0% | DOWN |
| BTCUSDT | 18% | 33% | 28% | 0% | DOWN |
| SEIUSDT | 18% | 30% | 29% | 0% | DOWN |
| ADAUSDT | 18% | 32% | 30% | 0% | DOWN |
| SOLUSDT | 17% | 34% | 29% | 0% | DOWN |
| INJUSDT | 17% | 31% | 29% | 0% | DOWN |
| HBARUSDT | 17% | 33% | 28% | 0% | DOWN |
| LTCUSDT | 17% | 19% | 29% | 0% |  |
| APTUSDT | 16% | 29% | 0% | 26% | DOWN |
| NEARUSDT | 15% | 30% | 30% | 0% | DOWN |
| WIFUSDT | 15% | 31% | 28% | 0% | DOWN |
| ETCUSDT | 14% | 15% | 30% | 0% |  |
| TIAUSDT | 14% | 28% | 27% | 0% | DOWN |
| ARBUSDT | 12% | 22% | 0% | 35% |  |
| AAVEUSDT | 12% | 21% | 25% | 0% |  |
