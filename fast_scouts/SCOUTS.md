# Fast scouts (15-minute candles, 4-hour horizon) — forward record

Updated 2026-12-26 19:01 UTC. Predictions so far: 5831; scored (horizon passed): 5711. Current models trained to 2026-11-03; historical rows may use earlier models. Every prediction is written before its outcome is known. Information only: no bot trades these.


Prospective paper markouts: prospective_fastup_summary.json (separate hashed model cohorts; no real fills).
| Scout | forward AUC | flagged calls | hit rate when flagged | base rate | paper P&L of flags after costs |
|---|---|---|---|---|---|
| UpScout | 0.625 | 82 | 46.3% | 11.3% | +73 bp/trade |
| DownScout | 0.657 | 87 | 33.3% | 16.5% | -55 bp/trade |

Skill is real only if forward AUC stays above 0.55 and flagged hit rates stay above the base rate over hundreds of scored calls (history: UpScout AUC 0.61, DownScout 0.57 in 2025–26).

## Latest call (2026-12-26T18:45 UTC)

| coin | P(up move 4h) | P(down move 4h) | P(trend turns up) | P(trend turns down) | flags |
|---|---|---|---|---|---|
| TRXUSDT | 11% | 7% | 30% | 0% |  |
| AVAXUSDT | 9% | 8% | 0% | 20% |  |
| UNIUSDT | 9% | 6% | 0% | 17% |  |
| HBARUSDT | 8% | 6% | 23% | 0% |  |
| ADAUSDT | 8% | 6% | 0% | 19% |  |
| SUIUSDT | 8% | 6% | 0% | 18% |  |
| ATOMUSDT | 8% | 8% | 23% | 0% |  |
| ETCUSDT | 8% | 6% | 0% | 19% |  |
| SEIUSDT | 8% | 7% | 22% | 0% |  |
| APTUSDT | 7% | 6% | 20% | 0% |  |
| FILUSDT | 7% | 6% | 23% | 0% |  |
| SOLUSDT | 7% | 6% | 0% | 18% |  |
| LINKUSDT | 7% | 6% | 0% | 18% |  |
| OPUSDT | 7% | 6% | 22% | 0% |  |
| XRPUSDT | 7% | 6% | 0% | 18% |  |
| XLMUSDT | 7% | 6% | 22% | 0% |  |
| ETHUSDT | 7% | 6% | 0% | 16% |  |
| DOTUSDT | 7% | 7% | 22% | 0% |  |
| AAVEUSDT | 7% | 6% | 0% | 15% |  |
| WIFUSDT | 7% | 6% | 21% | 0% |  |
| NEARUSDT | 7% | 6% | 0% | 16% |  |
| BTCUSDT | 6% | 6% | 0% | 17% |  |
| BNBUSDT | 6% | 6% | 0% | 17% |  |
| TIAUSDT | 6% | 5% | 20% | 0% |  |
| DOGEUSDT | 6% | 6% | 19% | 0% |  |
| LTCUSDT | 6% | 6% | 22% | 0% |  |
| ARBUSDT | 6% | 5% | 19% | 0% |  |
| BCHUSDT | 6% | 5% | 15% | 0% |  |
| INJUSDT | 6% | 5% | 0% | 15% |  |
| 1000PEPEUSDT | 4% | 4% | 16% | 0% |  |
