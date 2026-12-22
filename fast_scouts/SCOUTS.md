# Fast scouts (15-minute candles, 4-hour horizon) — forward record

Updated 2026-12-22 23:13 UTC. Predictions so far: 3915; scored (horizon passed): 3886. Current models trained to 2026-11-03; historical rows may use earlier models. Every prediction is written before its outcome is known. Information only: no bot trades these.


Prospective paper markouts: prospective_fastup_summary.json (separate hashed model cohorts; no real fills).
| Scout | forward AUC | flagged calls | hit rate when flagged | base rate | paper P&L of flags after costs |
|---|---|---|---|---|---|
| UpScout | 0.664 | 62 | 61.3% | 12.8% | +197 bp/trade |
| DownScout | 0.622 | 87 | 33.3% | 17.2% | -55 bp/trade |

Skill is real only if forward AUC stays above 0.55 and flagged hit rates stay above the base rate over hundreds of scored calls (history: UpScout AUC 0.61, DownScout 0.57 in 2025–26).

## Latest call (2026-12-22T22:45 UTC)

| coin | P(up move 4h) | P(down move 4h) | P(trend turns up) | P(trend turns down) | flags |
|---|---|---|---|---|---|
| TRXUSDT | 29% | 11% | 0% | 23% | UP |
| AVAXUSDT | 29% | 10% | 0% | 21% | UP |
| SUIUSDT | 28% | 9% | 0% | 21% | UP |
| XLMUSDT | 28% | 10% | 0% | 22% | UP |
| DOTUSDT | 27% | 10% | 0% | 21% | UP |
| ADAUSDT | 27% | 9% | 0% | 21% | UP |
| HBARUSDT | 27% | 9% | 0% | 20% | UP |
| AAVEUSDT | 27% | 10% | 0% | 21% | UP |
| ATOMUSDT | 26% | 10% | 0% | 25% | UP |
| TIAUSDT | 26% | 8% | 0% | 19% | UP |
| ETHUSDT | 26% | 9% | 0% | 22% | UP |
| XRPUSDT | 26% | 9% | 0% | 22% | UP |
| APTUSDT | 25% | 11% | 0% | 21% | UP |
| WIFUSDT | 25% | 9% | 0% | 21% | UP |
| BNBUSDT | 25% | 10% | 0% | 23% | UP |
| SOLUSDT | 24% | 9% | 0% | 22% | UP |
| ETCUSDT | 24% | 8% | 0% | 20% | UP |
| BTCUSDT | 24% | 10% | 0% | 25% | UP |
| UNIUSDT | 24% | 9% | 0% | 20% |  |
| ARBUSDT | 24% | 9% | 0% | 23% |  |
| LINKUSDT | 23% | 10% | 0% | 22% |  |
| LTCUSDT | 23% | 9% | 0% | 21% |  |
| OPUSDT | 22% | 11% | 0% | 26% |  |
| DOGEUSDT | 22% | 10% | 0% | 23% |  |
| SEIUSDT | 20% | 7% | 0% | 20% |  |
| BCHUSDT | 20% | 8% | 0% | 19% |  |
| NEARUSDT | 19% | 9% | 0% | 24% |  |
| FILUSDT | 18% | 9% | 0% | 20% |  |
| INJUSDT | 16% | 8% | 0% | 19% |  |
