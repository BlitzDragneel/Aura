# Fast scouts (15-minute candles, 4-hour horizon) — forward record

Updated 2026-12-26 01:50 UTC. Predictions so far: 5261; scored (horizon passed): 5111. Current models trained to 2026-11-03; historical rows may use earlier models. Every prediction is written before its outcome is known. Information only: no bot trades these.


Prospective paper markouts: prospective_fastup_summary.json (separate hashed model cohorts; no real fills).
| Scout | forward AUC | flagged calls | hit rate when flagged | base rate | paper P&L of flags after costs |
|---|---|---|---|---|---|
| UpScout | 0.606 | 82 | 46.3% | 12.6% | +73 bp/trade |
| DownScout | 0.674 | 87 | 33.3% | 16.4% | -55 bp/trade |

Skill is real only if forward AUC stays above 0.55 and flagged hit rates stay above the base rate over hundreds of scored calls (history: UpScout AUC 0.61, DownScout 0.57 in 2025–26).

## Latest call (2026-12-26T01:30 UTC)

| coin | P(up move 4h) | P(down move 4h) | P(trend turns up) | P(trend turns down) | flags |
|---|---|---|---|---|---|
| TIAUSDT | 12% | 12% | 0% | 28% |  |
| 1000PEPEUSDT | 10% | 7% | 0% | 23% |  |
| ARBUSDT | 10% | 9% | 0% | 25% |  |
| NEARUSDT | 9% | 8% | 0% | 24% |  |
| FILUSDT | 9% | 9% | 0% | 23% |  |
| APTUSDT | 9% | 8% | 0% | 23% |  |
| BCHUSDT | 9% | 8% | 0% | 21% |  |
| OPUSDT | 9% | 9% | 0% | 23% |  |
| ETCUSDT | 9% | 8% | 0% | 22% |  |
| UNIUSDT | 9% | 7% | 0% | 22% |  |
| BTCUSDT | 9% | 8% | 0% | 24% |  |
| LINKUSDT | 9% | 7% | 0% | 21% |  |
| ETHUSDT | 9% | 7% | 21% | 0% |  |
| INJUSDT | 9% | 7% | 0% | 22% |  |
| TRXUSDT | 8% | 6% | 21% | 0% |  |
| SUIUSDT | 8% | 7% | 0% | 22% |  |
| DOGEUSDT | 8% | 8% | 21% | 0% |  |
| XLMUSDT | 8% | 8% | 0% | 23% |  |
| ADAUSDT | 8% | 9% | 0% | 23% |  |
| SEIUSDT | 8% | 7% | 0% | 21% |  |
| DOTUSDT | 8% | 8% | 0% | 22% |  |
| AVAXUSDT | 8% | 9% | 0% | 20% |  |
| HBARUSDT | 8% | 8% | 0% | 22% |  |
| WIFUSDT | 8% | 8% | 0% | 23% |  |
| ATOMUSDT | 8% | 7% | 0% | 22% |  |
| SOLUSDT | 8% | 8% | 21% | 0% |  |
| AAVEUSDT | 8% | 7% | 0% | 20% |  |
| BNBUSDT | 8% | 8% | 18% | 0% |  |
| LTCUSDT | 7% | 5% | 0% | 20% |  |
| XRPUSDT | 7% | 7% | 17% | 0% |  |
