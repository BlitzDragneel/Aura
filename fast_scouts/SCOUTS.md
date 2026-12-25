# Fast scouts (15-minute candles, 4-hour horizon) — forward record

Updated 2026-12-25 06:01 UTC. Predictions so far: 4571; scored (horizon passed): 4421. Current models trained to 2026-11-03; historical rows may use earlier models. Every prediction is written before its outcome is known. Information only: no bot trades these.


Prospective paper markouts: prospective_fastup_summary.json (separate hashed model cohorts; no real fills).
| Scout | forward AUC | flagged calls | hit rate when flagged | base rate | paper P&L of flags after costs |
|---|---|---|---|---|---|
| UpScout | 0.637 | 82 | 46.3% | 12.9% | +73 bp/trade |
| DownScout | 0.627 | 87 | 33.3% | 16.8% | -55 bp/trade |

Skill is real only if forward AUC stays above 0.55 and flagged hit rates stay above the base rate over hundreds of scored calls (history: UpScout AUC 0.61, DownScout 0.57 in 2025–26).

## Latest call (2026-12-25T05:45 UTC)

| coin | P(up move 4h) | P(down move 4h) | P(trend turns up) | P(trend turns down) | flags |
|---|---|---|---|---|---|
| BNBUSDT | 12% | 9% | 0% | 24% |  |
| BTCUSDT | 11% | 9% | 0% | 25% |  |
| TRXUSDT | 11% | 6% | 0% | 19% |  |
| BCHUSDT | 11% | 8% | 0% | 26% |  |
| HBARUSDT | 11% | 7% | 0% | 24% |  |
| XLMUSDT | 10% | 7% | 0% | 25% |  |
| ATOMUSDT | 10% | 7% | 26% | 0% |  |
| XRPUSDT | 10% | 8% | 19% | 0% |  |
| ADAUSDT | 10% | 7% | 0% | 24% |  |
| SOLUSDT | 9% | 7% | 0% | 23% |  |
| DOGEUSDT | 9% | 8% | 0% | 23% |  |
| FILUSDT | 9% | 9% | 0% | 24% |  |
| AAVEUSDT | 9% | 8% | 0% | 23% |  |
| SUIUSDT | 9% | 7% | 0% | 24% |  |
| ETCUSDT | 9% | 8% | 0% | 24% |  |
| 1000PEPEUSDT | 9% | 9% | 0% | 26% |  |
| UNIUSDT | 9% | 7% | 0% | 22% |  |
| SEIUSDT | 9% | 8% | 0% | 23% |  |
| ETHUSDT | 9% | 8% | 0% | 24% |  |
| LTCUSDT | 9% | 6% | 0% | 22% |  |
| LINKUSDT | 9% | 7% | 21% | 0% |  |
| OPUSDT | 9% | 9% | 0% | 26% |  |
| APTUSDT | 9% | 8% | 20% | 0% |  |
| AVAXUSDT | 9% | 7% | 0% | 25% |  |
| DOTUSDT | 9% | 9% | 0% | 24% |  |
| NEARUSDT | 8% | 7% | 0% | 22% |  |
| TIAUSDT | 8% | 9% | 0% | 25% |  |
| WIFUSDT | 8% | 7% | 0% | 26% |  |
| INJUSDT | 7% | 7% | 19% | 0% |  |
| ARBUSDT | 6% | 7% | 0% | 23% |  |
