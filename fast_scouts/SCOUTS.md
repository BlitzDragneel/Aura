# Fast scouts (15-minute candles, 4-hour horizon) — forward record

Updated 2026-12-25 21:41 UTC. Predictions so far: 5111; scored (horizon passed): 4961. Current models trained to 2026-11-03; historical rows may use earlier models. Every prediction is written before its outcome is known. Information only: no bot trades these.


Prospective paper markouts: prospective_fastup_summary.json (separate hashed model cohorts; no real fills).
| Scout | forward AUC | flagged calls | hit rate when flagged | base rate | paper P&L of flags after costs |
|---|---|---|---|---|---|
| UpScout | 0.609 | 82 | 46.3% | 12.5% | +73 bp/trade |
| DownScout | 0.662 | 87 | 33.3% | 16.9% | -55 bp/trade |

Skill is real only if forward AUC stays above 0.55 and flagged hit rates stay above the base rate over hundreds of scored calls (history: UpScout AUC 0.61, DownScout 0.57 in 2025–26).

## Latest call (2026-12-25T21:15 UTC)

| coin | P(up move 4h) | P(down move 4h) | P(trend turns up) | P(trend turns down) | flags |
|---|---|---|---|---|---|
| LTCUSDT | 12% | 9% | 28% | 0% |  |
| TRXUSDT | 11% | 8% | 0% | 21% |  |
| TIAUSDT | 10% | 7% | 0% | 20% |  |
| FILUSDT | 10% | 8% | 26% | 0% |  |
| ETHUSDT | 10% | 7% | 0% | 22% |  |
| XRPUSDT | 10% | 7% | 0% | 23% |  |
| OPUSDT | 10% | 7% | 26% | 0% |  |
| DOTUSDT | 10% | 7% | 24% | 0% |  |
| BTCUSDT | 10% | 6% | 0% | 22% |  |
| LINKUSDT | 10% | 8% | 0% | 22% |  |
| 1000PEPEUSDT | 10% | 7% | 25% | 0% |  |
| SUIUSDT | 9% | 7% | 24% | 0% |  |
| APTUSDT | 9% | 7% | 0% | 22% |  |
| ETCUSDT | 9% | 8% | 24% | 0% |  |
| AVAXUSDT | 9% | 7% | 24% | 0% |  |
| NEARUSDT | 9% | 6% | 26% | 0% |  |
| SEIUSDT | 9% | 7% | 0% | 21% |  |
| AAVEUSDT | 9% | 6% | 24% | 0% |  |
| DOGEUSDT | 9% | 7% | 25% | 0% |  |
| ADAUSDT | 9% | 7% | 25% | 0% |  |
| SOLUSDT | 8% | 6% | 0% | 18% |  |
| INJUSDT | 8% | 6% | 23% | 0% |  |
| ATOMUSDT | 8% | 7% | 23% | 0% |  |
| BCHUSDT | 8% | 6% | 0% | 20% |  |
| BNBUSDT | 8% | 6% | 23% | 0% |  |
| HBARUSDT | 8% | 6% | 0% | 18% |  |
| UNIUSDT | 8% | 6% | 0% | 18% |  |
| ARBUSDT | 7% | 5% | 0% | 17% |  |
| WIFUSDT | 7% | 5% | 0% | 17% |  |
| XLMUSDT | 7% | 5% | 0% | 17% |  |
