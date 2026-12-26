# Fast scouts (15-minute candles, 4-hour horizon) — forward record

Updated 2026-12-26 19:27 UTC. Predictions so far: 5861; scored (horizon passed): 5711. Current models trained to 2026-11-03; historical rows may use earlier models. Every prediction is written before its outcome is known. Information only: no bot trades these.


Prospective paper markouts: prospective_fastup_summary.json (separate hashed model cohorts; no real fills).
| Scout | forward AUC | flagged calls | hit rate when flagged | base rate | paper P&L of flags after costs |
|---|---|---|---|---|---|
| UpScout | 0.625 | 82 | 46.3% | 11.3% | +73 bp/trade |
| DownScout | 0.657 | 87 | 33.3% | 16.5% | -55 bp/trade |

Skill is real only if forward AUC stays above 0.55 and flagged hit rates stay above the base rate over hundreds of scored calls (history: UpScout AUC 0.61, DownScout 0.57 in 2025–26).

## Latest call (2026-12-26T19:00 UTC)

| coin | P(up move 4h) | P(down move 4h) | P(trend turns up) | P(trend turns down) | flags |
|---|---|---|---|---|---|
| HBARUSDT | 11% | 8% | 23% | 0% |  |
| ADAUSDT | 10% | 7% | 0% | 20% |  |
| TRXUSDT | 10% | 7% | 30% | 0% |  |
| ATOMUSDT | 10% | 9% | 25% | 0% |  |
| UNIUSDT | 10% | 7% | 0% | 21% |  |
| SEIUSDT | 10% | 7% | 23% | 0% |  |
| ETCUSDT | 10% | 8% | 0% | 23% |  |
| SUIUSDT | 9% | 7% | 0% | 19% |  |
| AVAXUSDT | 9% | 9% | 0% | 21% |  |
| ARBUSDT | 9% | 8% | 23% | 0% |  |
| APTUSDT | 9% | 7% | 24% | 0% |  |
| WIFUSDT | 9% | 7% | 19% | 0% |  |
| LINKUSDT | 8% | 7% | 0% | 21% |  |
| FILUSDT | 8% | 6% | 22% | 0% |  |
| DOTUSDT | 7% | 7% | 21% | 0% |  |
| TIAUSDT | 7% | 6% | 20% | 0% |  |
| ETHUSDT | 7% | 7% | 0% | 20% |  |
| OPUSDT | 7% | 6% | 21% | 0% |  |
| XLMUSDT | 7% | 7% | 20% | 0% |  |
| DOGEUSDT | 7% | 6% | 23% | 0% |  |
| XRPUSDT | 7% | 7% | 0% | 18% |  |
| SOLUSDT | 7% | 7% | 0% | 18% |  |
| BTCUSDT | 7% | 7% | 0% | 19% |  |
| AAVEUSDT | 7% | 6% | 0% | 17% |  |
| NEARUSDT | 6% | 6% | 0% | 17% |  |
| BNBUSDT | 6% | 6% | 0% | 19% |  |
| LTCUSDT | 6% | 6% | 23% | 0% |  |
| INJUSDT | 6% | 6% | 0% | 18% |  |
| BCHUSDT | 5% | 5% | 0% | 19% |  |
| 1000PEPEUSDT | 4% | 5% | 16% | 0% |  |
