# Fast scouts (15-minute candles, 4-hour horizon) — forward record

Updated 2026-12-23 17:38 UTC. Predictions so far: 4002; scored (horizon passed): 3973. Current models trained to 2026-11-03; historical rows may use earlier models. Every prediction is written before its outcome is known. Information only: no bot trades these.


Prospective paper markouts: prospective_fastup_summary.json (separate hashed model cohorts; no real fills).
| Scout | forward AUC | flagged calls | hit rate when flagged | base rate | paper P&L of flags after costs |
|---|---|---|---|---|---|
| UpScout | 0.659 | 80 | 47.5% | 12.5% | +80 bp/trade |
| DownScout | 0.613 | 87 | 33.3% | 17.8% | -55 bp/trade |

Skill is real only if forward AUC stays above 0.55 and flagged hit rates stay above the base rate over hundreds of scored calls (history: UpScout AUC 0.61, DownScout 0.57 in 2025–26).

## Latest call (2026-12-23T17:15 UTC)

| coin | P(up move 4h) | P(down move 4h) | P(trend turns up) | P(trend turns down) | flags |
|---|---|---|---|---|---|
| LTCUSDT | 10% | 10% | 0% | 25% |  |
| TRXUSDT | 10% | 10% | 25% | 0% |  |
| ETHUSDT | 10% | 10% | 22% | 0% |  |
| BTCUSDT | 10% | 9% | 21% | 0% |  |
| INJUSDT | 10% | 9% | 25% | 0% |  |
| UNIUSDT | 10% | 10% | 0% | 25% |  |
| AVAXUSDT | 9% | 10% | 0% | 22% |  |
| XLMUSDT | 9% | 9% | 23% | 0% |  |
| APTUSDT | 9% | 10% | 0% | 23% |  |
| ATOMUSDT | 9% | 9% | 0% | 23% |  |
| BNBUSDT | 9% | 9% | 23% | 0% |  |
| SUIUSDT | 9% | 9% | 0% | 23% |  |
| AAVEUSDT | 9% | 9% | 0% | 19% |  |
| WIFUSDT | 9% | 9% | 0% | 24% |  |
| ARBUSDT | 9% | 9% | 0% | 24% |  |
| XRPUSDT | 8% | 9% | 0% | 22% |  |
| NEARUSDT | 8% | 9% | 22% | 0% |  |
| LINKUSDT | 8% | 9% | 0% | 21% |  |
| DOTUSDT | 8% | 9% | 21% | 0% |  |
| OPUSDT | 8% | 9% | 0% | 23% |  |
| HBARUSDT | 8% | 9% | 0% | 23% |  |
| SOLUSDT | 8% | 9% | 22% | 0% |  |
| ETCUSDT | 8% | 9% | 21% | 0% |  |
| ADAUSDT | 8% | 9% | 22% | 0% |  |
| DOGEUSDT | 7% | 8% | 20% | 0% |  |
| SEIUSDT | 7% | 8% | 20% | 0% |  |
| FILUSDT | 7% | 8% | 0% | 22% |  |
| TIAUSDT | 7% | 8% | 21% | 20% |  |
| BCHUSDT | 7% | 9% | 22% | 0% |  |
