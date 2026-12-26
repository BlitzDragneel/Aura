# Fast scouts (15-minute candles, 4-hour horizon) — forward record

Updated 2026-12-26 06:01 UTC. Predictions so far: 5411; scored (horizon passed): 5291. Current models trained to 2026-11-03; historical rows may use earlier models. Every prediction is written before its outcome is known. Information only: no bot trades these.


Prospective paper markouts: prospective_fastup_summary.json (separate hashed model cohorts; no real fills).
| Scout | forward AUC | flagged calls | hit rate when flagged | base rate | paper P&L of flags after costs |
|---|---|---|---|---|---|
| UpScout | 0.612 | 82 | 46.3% | 12.2% | +73 bp/trade |
| DownScout | 0.643 | 87 | 33.3% | 17.5% | -55 bp/trade |

Skill is real only if forward AUC stays above 0.55 and flagged hit rates stay above the base rate over hundreds of scored calls (history: UpScout AUC 0.61, DownScout 0.57 in 2025–26).

## Latest call (2026-12-26T05:45 UTC)

| coin | P(up move 4h) | P(down move 4h) | P(trend turns up) | P(trend turns down) | flags |
|---|---|---|---|---|---|
| TRXUSDT | 13% | 8% | 30% | 0% |  |
| NEARUSDT | 11% | 12% | 25% | 0% |  |
| TIAUSDT | 8% | 8% | 22% | 0% |  |
| BNBUSDT | 8% | 8% | 23% | 0% |  |
| OPUSDT | 7% | 7% | 23% | 0% |  |
| INJUSDT | 7% | 7% | 22% | 0% |  |
| AVAXUSDT | 7% | 9% | 24% | 0% |  |
| ATOMUSDT | 7% | 6% | 22% | 0% |  |
| APTUSDT | 7% | 7% | 22% | 0% |  |
| ARBUSDT | 6% | 7% | 22% | 0% |  |
| SEIUSDT | 6% | 6% | 22% | 0% |  |
| HBARUSDT | 6% | 7% | 22% | 0% |  |
| UNIUSDT | 6% | 6% | 21% | 0% |  |
| SUIUSDT | 6% | 6% | 22% | 0% |  |
| LINKUSDT | 6% | 7% | 23% | 0% |  |
| ADAUSDT | 6% | 7% | 21% | 0% |  |
| ETHUSDT | 6% | 7% | 21% | 0% |  |
| DOGEUSDT | 6% | 6% | 22% | 0% |  |
| BTCUSDT | 6% | 7% | 22% | 0% |  |
| FILUSDT | 6% | 7% | 21% | 0% |  |
| DOTUSDT | 6% | 7% | 21% | 0% |  |
| WIFUSDT | 6% | 6% | 21% | 0% |  |
| AAVEUSDT | 6% | 5% | 23% | 0% |  |
| 1000PEPEUSDT | 6% | 6% | 21% | 0% |  |
| BCHUSDT | 6% | 7% | 21% | 0% |  |
| XLMUSDT | 6% | 8% | 22% | 0% |  |
| LTCUSDT | 6% | 6% | 20% | 0% |  |
| ETCUSDT | 5% | 7% | 21% | 0% |  |
| SOLUSDT | 5% | 7% | 21% | 0% |  |
| XRPUSDT | 5% | 6% | 20% | 0% |  |
