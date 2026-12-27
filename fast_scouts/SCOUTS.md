# Fast scouts (15-minute candles, 4-hour horizon) — forward record

Updated 2026-12-27 07:01 UTC. Predictions so far: 6281; scored (horizon passed): 6161. Current models trained to 2026-11-03; historical rows may use earlier models. Every prediction is written before its outcome is known. Information only: no bot trades these.


Prospective paper markouts: prospective_fastup_summary.json (separate hashed model cohorts; no real fills).
| Scout | forward AUC | flagged calls | hit rate when flagged | base rate | paper P&L of flags after costs |
|---|---|---|---|---|---|
| UpScout | 0.635 | 82 | 46.3% | 10.7% | +73 bp/trade |
| DownScout | 0.668 | 87 | 33.3% | 15.7% | -55 bp/trade |

Skill is real only if forward AUC stays above 0.55 and flagged hit rates stay above the base rate over hundreds of scored calls (history: UpScout AUC 0.61, DownScout 0.57 in 2025–26).

## Latest call (2026-12-27T06:45 UTC)

| coin | P(up move 4h) | P(down move 4h) | P(trend turns up) | P(trend turns down) | flags |
|---|---|---|---|---|---|
| UNIUSDT | 12% | 13% | 0% | 30% |  |
| AAVEUSDT | 9% | 9% | 0% | 23% |  |
| BNBUSDT | 8% | 9% | 0% | 23% |  |
| BCHUSDT | 8% | 8% | 0% | 22% |  |
| INJUSDT | 8% | 9% | 0% | 22% |  |
| ATOMUSDT | 7% | 9% | 0% | 23% |  |
| NEARUSDT | 7% | 8% | 0% | 20% |  |
| HBARUSDT | 7% | 8% | 0% | 23% |  |
| LTCUSDT | 7% | 8% | 0% | 23% |  |
| APTUSDT | 7% | 8% | 0% | 23% |  |
| ADAUSDT | 7% | 8% | 0% | 22% |  |
| TIAUSDT | 7% | 7% | 0% | 21% |  |
| XRPUSDT | 6% | 8% | 0% | 19% |  |
| SOLUSDT | 6% | 8% | 0% | 22% |  |
| FILUSDT | 6% | 7% | 0% | 22% |  |
| SEIUSDT | 6% | 8% | 0% | 22% |  |
| WIFUSDT | 6% | 7% | 0% | 22% |  |
| ETCUSDT | 6% | 8% | 0% | 24% |  |
| SUIUSDT | 6% | 7% | 0% | 23% |  |
| OPUSDT | 6% | 7% | 0% | 24% |  |
| DOGEUSDT | 6% | 7% | 0% | 21% |  |
| DOTUSDT | 6% | 7% | 0% | 23% |  |
| 1000PEPEUSDT | 6% | 8% | 0% | 22% |  |
| LINKUSDT | 6% | 6% | 0% | 20% |  |
| AVAXUSDT | 5% | 7% | 0% | 22% |  |
| TRXUSDT | 5% | 5% | 16% | 0% |  |
| ARBUSDT | 5% | 7% | 18% | 0% |  |
| ETHUSDT | 5% | 5% | 0% | 17% |  |
| XLMUSDT | 5% | 7% | 0% | 22% |  |
| BTCUSDT | 4% | 5% | 0% | 16% |  |
