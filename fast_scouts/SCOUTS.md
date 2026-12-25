# Fast scouts (15-minute candles, 4-hour horizon) — forward record

Updated 2026-12-25 04:01 UTC. Predictions so far: 4511; scored (horizon passed): 4361. Current models trained to 2026-11-03; historical rows may use earlier models. Every prediction is written before its outcome is known. Information only: no bot trades these.


Prospective paper markouts: prospective_fastup_summary.json (separate hashed model cohorts; no real fills).
| Scout | forward AUC | flagged calls | hit rate when flagged | base rate | paper P&L of flags after costs |
|---|---|---|---|---|---|
| UpScout | 0.636 | 82 | 46.3% | 13.1% | +73 bp/trade |
| DownScout | 0.621 | 87 | 33.3% | 17.0% | -55 bp/trade |

Skill is real only if forward AUC stays above 0.55 and flagged hit rates stay above the base rate over hundreds of scored calls (history: UpScout AUC 0.61, DownScout 0.57 in 2025–26).

## Latest call (2026-12-25T03:45 UTC)

| coin | P(up move 4h) | P(down move 4h) | P(trend turns up) | P(trend turns down) | flags |
|---|---|---|---|---|---|
| UNIUSDT | 10% | 7% | 0% | 23% |  |
| XLMUSDT | 10% | 6% | 26% | 23% |  |
| BNBUSDT | 10% | 7% | 0% | 22% |  |
| XRPUSDT | 9% | 6% | 0% | 18% |  |
| ATOMUSDT | 9% | 6% | 0% | 21% |  |
| BTCUSDT | 9% | 6% | 0% | 22% |  |
| TRXUSDT | 9% | 5% | 23% | 0% |  |
| HBARUSDT | 9% | 6% | 0% | 20% |  |
| SOLUSDT | 8% | 5% | 0% | 20% |  |
| SUIUSDT | 8% | 5% | 0% | 19% |  |
| ETHUSDT | 8% | 7% | 0% | 20% |  |
| AVAXUSDT | 8% | 6% | 23% | 0% |  |
| ADAUSDT | 8% | 6% | 0% | 20% |  |
| 1000PEPEUSDT | 8% | 7% | 23% | 0% |  |
| AAVEUSDT | 8% | 6% | 23% | 0% |  |
| SEIUSDT | 8% | 7% | 0% | 21% |  |
| ETCUSDT | 8% | 6% | 0% | 19% |  |
| OPUSDT | 8% | 7% | 0% | 20% |  |
| WIFUSDT | 8% | 5% | 23% | 0% |  |
| LTCUSDT | 8% | 6% | 22% | 0% |  |
| LINKUSDT | 8% | 5% | 22% | 0% |  |
| DOGEUSDT | 8% | 7% | 22% | 0% |  |
| APTUSDT | 8% | 6% | 0% | 17% |  |
| NEARUSDT | 8% | 5% | 0% | 18% |  |
| BCHUSDT | 8% | 7% | 22% | 0% |  |
| TIAUSDT | 7% | 6% | 22% | 0% |  |
| DOTUSDT | 7% | 6% | 0% | 18% |  |
| FILUSDT | 7% | 7% | 21% | 0% |  |
| INJUSDT | 7% | 6% | 20% | 0% |  |
| ARBUSDT | 6% | 5% | 21% | 0% |  |
