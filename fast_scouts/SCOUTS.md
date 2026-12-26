# Fast scouts (15-minute candles, 4-hour horizon) — forward record

Updated 2026-12-26 02:01 UTC. Predictions so far: 5291; scored (horizon passed): 5141. Current models trained to 2026-11-03; historical rows may use earlier models. Every prediction is written before its outcome is known. Information only: no bot trades these.


Prospective paper markouts: prospective_fastup_summary.json (separate hashed model cohorts; no real fills).
| Scout | forward AUC | flagged calls | hit rate when flagged | base rate | paper P&L of flags after costs |
|---|---|---|---|---|---|
| UpScout | 0.607 | 82 | 46.3% | 12.5% | +73 bp/trade |
| DownScout | 0.675 | 87 | 33.3% | 16.3% | -55 bp/trade |

Skill is real only if forward AUC stays above 0.55 and flagged hit rates stay above the base rate over hundreds of scored calls (history: UpScout AUC 0.61, DownScout 0.57 in 2025–26).

## Latest call (2026-12-26T01:45 UTC)

| coin | P(up move 4h) | P(down move 4h) | P(trend turns up) | P(trend turns down) | flags |
|---|---|---|---|---|---|
| 1000PEPEUSDT | 9% | 6% | 0% | 21% |  |
| TIAUSDT | 9% | 9% | 0% | 24% |  |
| ARBUSDT | 9% | 8% | 0% | 24% |  |
| NEARUSDT | 9% | 7% | 0% | 23% |  |
| OPUSDT | 9% | 8% | 0% | 22% |  |
| FILUSDT | 8% | 8% | 0% | 22% |  |
| UNIUSDT | 8% | 7% | 0% | 21% |  |
| BTCUSDT | 8% | 7% | 0% | 22% |  |
| ADAUSDT | 8% | 8% | 0% | 23% |  |
| INJUSDT | 8% | 6% | 0% | 21% |  |
| DOGEUSDT | 7% | 8% | 18% | 0% |  |
| AVAXUSDT | 7% | 8% | 0% | 18% |  |
| ETHUSDT | 7% | 6% | 18% | 0% |  |
| BCHUSDT | 7% | 7% | 0% | 21% |  |
| ETCUSDT | 7% | 7% | 0% | 21% |  |
| XLMUSDT | 7% | 8% | 0% | 22% |  |
| APTUSDT | 7% | 7% | 0% | 21% |  |
| SEIUSDT | 7% | 7% | 0% | 19% |  |
| WIFUSDT | 7% | 8% | 0% | 22% |  |
| ATOMUSDT | 7% | 7% | 0% | 19% |  |
| DOTUSDT | 7% | 7% | 0% | 20% |  |
| SUIUSDT | 7% | 7% | 0% | 21% |  |
| LINKUSDT | 7% | 7% | 0% | 19% |  |
| HBARUSDT | 7% | 7% | 0% | 20% |  |
| AAVEUSDT | 7% | 7% | 0% | 21% |  |
| BNBUSDT | 7% | 7% | 17% | 0% |  |
| XRPUSDT | 7% | 7% | 16% | 0% |  |
| SOLUSDT | 7% | 8% | 18% | 0% |  |
| LTCUSDT | 6% | 5% | 0% | 19% |  |
| TRXUSDT | 6% | 5% | 17% | 0% |  |
