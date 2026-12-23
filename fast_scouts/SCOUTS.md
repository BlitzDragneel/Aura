# Fast scouts (15-minute candles, 4-hour horizon) — forward record

Updated 2026-12-23 22:16 UTC. Predictions so far: 4031; scored (horizon passed): 4002. Current models trained to 2026-11-03; historical rows may use earlier models. Every prediction is written before its outcome is known. Information only: no bot trades these.


Prospective paper markouts: prospective_fastup_summary.json (separate hashed model cohorts; no real fills).
| Scout | forward AUC | flagged calls | hit rate when flagged | base rate | paper P&L of flags after costs |
|---|---|---|---|---|---|
| UpScout | 0.656 | 80 | 47.5% | 12.6% | +80 bp/trade |
| DownScout | 0.614 | 87 | 33.3% | 17.6% | -55 bp/trade |

Skill is real only if forward AUC stays above 0.55 and flagged hit rates stay above the base rate over hundreds of scored calls (history: UpScout AUC 0.61, DownScout 0.57 in 2025–26).

## Latest call (2026-12-23T22:00 UTC)

| coin | P(up move 4h) | P(down move 4h) | P(trend turns up) | P(trend turns down) | flags |
|---|---|---|---|---|---|
| TRXUSDT | 17% | 12% | 0% | 27% |  |
| AAVEUSDT | 14% | 10% | 0% | 24% |  |
| AVAXUSDT | 13% | 11% | 0% | 27% |  |
| ETHUSDT | 13% | 13% | 0% | 28% |  |
| BNBUSDT | 12% | 12% | 0% | 28% |  |
| APTUSDT | 12% | 11% | 22% | 0% |  |
| OPUSDT | 12% | 12% | 0% | 29% |  |
| XRPUSDT | 12% | 11% | 0% | 25% |  |
| DOGEUSDT | 12% | 12% | 0% | 27% |  |
| XLMUSDT | 11% | 12% | 21% | 0% |  |
| UNIUSDT | 11% | 10% | 24% | 0% |  |
| HBARUSDT | 11% | 12% | 0% | 25% |  |
| LINKUSDT | 11% | 12% | 22% | 0% |  |
| DOTUSDT | 11% | 9% | 0% | 25% |  |
| SOLUSDT | 11% | 11% | 24% | 0% |  |
| BTCUSDT | 11% | 11% | 0% | 24% |  |
| SUIUSDT | 11% | 9% | 24% | 0% |  |
| ADAUSDT | 10% | 10% | 0% | 25% |  |
| ETCUSDT | 10% | 10% | 0% | 26% |  |
| SEIUSDT | 10% | 10% | 0% | 26% |  |
| BCHUSDT | 10% | 10% | 20% | 0% |  |
| WIFUSDT | 10% | 8% | 0% | 25% |  |
| TIAUSDT | 9% | 8% | 24% | 0% |  |
| ARBUSDT | 9% | 9% | 23% | 0% |  |
| INJUSDT | 9% | 9% | 17% | 0% |  |
| NEARUSDT | 9% | 9% | 24% | 0% |  |
| LTCUSDT | 9% | 10% | 21% | 0% |  |
| FILUSDT | 9% | 10% | 18% | 0% |  |
| ATOMUSDT | 8% | 13% | 19% | 0% |  |
