# Fast scouts (15-minute candles, 4-hour horizon) — forward record

Updated 2026-12-25 17:01 UTC. Predictions so far: 4961; scored (horizon passed): 4811. Current models trained to 2026-11-03; historical rows may use earlier models. Every prediction is written before its outcome is known. Information only: no bot trades these.


Prospective paper markouts: prospective_fastup_summary.json (separate hashed model cohorts; no real fills).
| Scout | forward AUC | flagged calls | hit rate when flagged | base rate | paper P&L of flags after costs |
|---|---|---|---|---|---|
| UpScout | 0.607 | 82 | 46.3% | 12.9% | +73 bp/trade |
| DownScout | 0.659 | 87 | 33.3% | 17.1% | -55 bp/trade |

Skill is real only if forward AUC stays above 0.55 and flagged hit rates stay above the base rate over hundreds of scored calls (history: UpScout AUC 0.61, DownScout 0.57 in 2025–26).

## Latest call (2026-12-25T16:45 UTC)

| coin | P(up move 4h) | P(down move 4h) | P(trend turns up) | P(trend turns down) | flags |
|---|---|---|---|---|---|
| ETCUSDT | 10% | 10% | 22% | 0% |  |
| DOTUSDT | 9% | 8% | 22% | 0% |  |
| 1000PEPEUSDT | 8% | 8% | 23% | 0% |  |
| TIAUSDT | 8% | 8% | 22% | 0% |  |
| BNBUSDT | 8% | 8% | 21% | 0% |  |
| TRXUSDT | 8% | 7% | 25% | 0% |  |
| BTCUSDT | 8% | 7% | 21% | 0% |  |
| ETHUSDT | 8% | 7% | 21% | 0% |  |
| AAVEUSDT | 8% | 7% | 20% | 0% |  |
| ATOMUSDT | 8% | 6% | 19% | 0% |  |
| FILUSDT | 7% | 8% | 20% | 0% |  |
| DOGEUSDT | 7% | 8% | 20% | 0% |  |
| LTCUSDT | 7% | 7% | 21% | 0% |  |
| HBARUSDT | 7% | 7% | 22% | 0% |  |
| SUIUSDT | 7% | 7% | 21% | 0% |  |
| SOLUSDT | 7% | 7% | 20% | 0% |  |
| XRPUSDT | 7% | 7% | 20% | 0% |  |
| AVAXUSDT | 7% | 7% | 20% | 0% |  |
| INJUSDT | 7% | 6% | 20% | 0% |  |
| NEARUSDT | 7% | 6% | 20% | 0% |  |
| SEIUSDT | 7% | 7% | 22% | 0% |  |
| LINKUSDT | 7% | 7% | 20% | 0% |  |
| BCHUSDT | 7% | 7% | 19% | 0% |  |
| APTUSDT | 7% | 6% | 20% | 0% |  |
| XLMUSDT | 7% | 6% | 22% | 0% |  |
| OPUSDT | 7% | 6% | 23% | 0% |  |
| WIFUSDT | 6% | 7% | 22% | 0% |  |
| ADAUSDT | 6% | 6% | 23% | 0% |  |
| ARBUSDT | 6% | 6% | 21% | 0% |  |
| UNIUSDT | 6% | 6% | 23% | 0% |  |
