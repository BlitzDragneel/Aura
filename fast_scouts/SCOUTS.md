# Fast scouts (15-minute candles, 4-hour horizon) — forward record

Updated 2026-12-25 03:01 UTC. Predictions so far: 4481; scored (horizon passed): 4331. Current models trained to 2026-11-03; historical rows may use earlier models. Every prediction is written before its outcome is known. Information only: no bot trades these.


Prospective paper markouts: prospective_fastup_summary.json (separate hashed model cohorts; no real fills).
| Scout | forward AUC | flagged calls | hit rate when flagged | base rate | paper P&L of flags after costs |
|---|---|---|---|---|---|
| UpScout | 0.636 | 82 | 46.3% | 13.2% | +73 bp/trade |
| DownScout | 0.621 | 87 | 33.3% | 17.1% | -55 bp/trade |

Skill is real only if forward AUC stays above 0.55 and flagged hit rates stay above the base rate over hundreds of scored calls (history: UpScout AUC 0.61, DownScout 0.57 in 2025–26).

## Latest call (2026-12-25T02:45 UTC)

| coin | P(up move 4h) | P(down move 4h) | P(trend turns up) | P(trend turns down) | flags |
|---|---|---|---|---|---|
| ATOMUSDT | 13% | 7% | 0% | 22% |  |
| XLMUSDT | 11% | 6% | 0% | 22% |  |
| BTCUSDT | 11% | 6% | 0% | 22% |  |
| XRPUSDT | 11% | 6% | 0% | 21% |  |
| HBARUSDT | 10% | 5% | 0% | 20% |  |
| TRXUSDT | 10% | 6% | 24% | 0% |  |
| BNBUSDT | 9% | 7% | 0% | 21% |  |
| UNIUSDT | 9% | 7% | 0% | 21% |  |
| SOLUSDT | 9% | 5% | 0% | 20% |  |
| BCHUSDT | 9% | 7% | 22% | 0% |  |
| AAVEUSDT | 9% | 6% | 0% | 20% |  |
| ETHUSDT | 9% | 7% | 0% | 19% |  |
| ADAUSDT | 9% | 6% | 0% | 21% |  |
| OPUSDT | 8% | 6% | 0% | 22% |  |
| FILUSDT | 8% | 7% | 0% | 20% |  |
| LTCUSDT | 8% | 6% | 0% | 18% |  |
| TIAUSDT | 8% | 6% | 18% | 0% |  |
| LINKUSDT | 8% | 5% | 0% | 18% |  |
| APTUSDT | 8% | 6% | 0% | 19% |  |
| SEIUSDT | 8% | 7% | 0% | 19% |  |
| SUIUSDT | 8% | 5% | 0% | 18% |  |
| WIFUSDT | 8% | 4% | 22% | 0% |  |
| AVAXUSDT | 8% | 6% | 21% | 0% |  |
| 1000PEPEUSDT | 8% | 7% | 20% | 0% |  |
| NEARUSDT | 8% | 5% | 0% | 18% |  |
| ETCUSDT | 8% | 6% | 0% | 18% |  |
| DOGEUSDT | 8% | 7% | 0% | 19% |  |
| INJUSDT | 7% | 5% | 23% | 0% |  |
| DOTUSDT | 7% | 6% | 0% | 20% |  |
| ARBUSDT | 6% | 5% | 20% | 0% |  |
