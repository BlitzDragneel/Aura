# Fast scouts (15-minute candles, 4-hour horizon) — forward record

Updated 2026-12-25 07:01 UTC. Predictions so far: 4601; scored (horizon passed): 4481. Current models trained to 2026-11-03; historical rows may use earlier models. Every prediction is written before its outcome is known. Information only: no bot trades these.


Prospective paper markouts: prospective_fastup_summary.json (separate hashed model cohorts; no real fills).
| Scout | forward AUC | flagged calls | hit rate when flagged | base rate | paper P&L of flags after costs |
|---|---|---|---|---|---|
| UpScout | 0.639 | 82 | 46.3% | 12.7% | +73 bp/trade |
| DownScout | 0.633 | 87 | 33.3% | 16.5% | -55 bp/trade |

Skill is real only if forward AUC stays above 0.55 and flagged hit rates stay above the base rate over hundreds of scored calls (history: UpScout AUC 0.61, DownScout 0.57 in 2025–26).

## Latest call (2026-12-25T06:45 UTC)

| coin | P(up move 4h) | P(down move 4h) | P(trend turns up) | P(trend turns down) | flags |
|---|---|---|---|---|---|
| TRXUSDT | 12% | 7% | 25% | 0% |  |
| XLMUSDT | 11% | 8% | 0% | 26% |  |
| SEIUSDT | 10% | 9% | 0% | 24% |  |
| XRPUSDT | 10% | 7% | 0% | 23% |  |
| BNBUSDT | 10% | 9% | 0% | 24% |  |
| BTCUSDT | 10% | 9% | 0% | 25% |  |
| BCHUSDT | 10% | 7% | 0% | 22% |  |
| ADAUSDT | 9% | 9% | 0% | 25% |  |
| HBARUSDT | 9% | 8% | 0% | 25% |  |
| LTCUSDT | 9% | 7% | 0% | 22% |  |
| ETHUSDT | 9% | 8% | 0% | 22% |  |
| SOLUSDT | 9% | 8% | 0% | 23% |  |
| SUIUSDT | 9% | 7% | 0% | 22% |  |
| DOTUSDT | 9% | 8% | 0% | 25% |  |
| AVAXUSDT | 9% | 7% | 0% | 24% |  |
| DOGEUSDT | 9% | 8% | 0% | 23% |  |
| ATOMUSDT | 8% | 7% | 24% | 0% |  |
| LINKUSDT | 8% | 7% | 0% | 20% |  |
| 1000PEPEUSDT | 8% | 8% | 0% | 24% |  |
| UNIUSDT | 8% | 7% | 0% | 21% |  |
| AAVEUSDT | 8% | 7% | 0% | 22% |  |
| FILUSDT | 8% | 8% | 0% | 23% |  |
| TIAUSDT | 8% | 8% | 0% | 24% |  |
| APTUSDT | 8% | 7% | 0% | 21% |  |
| OPUSDT | 8% | 8% | 0% | 25% |  |
| ETCUSDT | 8% | 8% | 0% | 23% |  |
| WIFUSDT | 8% | 7% | 0% | 25% |  |
| NEARUSDT | 8% | 6% | 0% | 21% |  |
| ARBUSDT | 7% | 7% | 0% | 24% |  |
| INJUSDT | 7% | 6% | 0% | 20% |  |
