# Fast scouts (15-minute candles, 4-hour horizon) — forward record

Updated 2026-12-25 22:01 UTC. Predictions so far: 5141; scored (horizon passed): 4991. Current models trained to 2026-11-03; historical rows may use earlier models. Every prediction is written before its outcome is known. Information only: no bot trades these.


Prospective paper markouts: prospective_fastup_summary.json (separate hashed model cohorts; no real fills).
| Scout | forward AUC | flagged calls | hit rate when flagged | base rate | paper P&L of flags after costs |
|---|---|---|---|---|---|
| UpScout | 0.611 | 82 | 46.3% | 12.5% | +73 bp/trade |
| DownScout | 0.665 | 87 | 33.3% | 16.8% | -55 bp/trade |

Skill is real only if forward AUC stays above 0.55 and flagged hit rates stay above the base rate over hundreds of scored calls (history: UpScout AUC 0.61, DownScout 0.57 in 2025–26).

## Latest call (2026-12-25T21:45 UTC)

| coin | P(up move 4h) | P(down move 4h) | P(trend turns up) | P(trend turns down) | flags |
|---|---|---|---|---|---|
| TIAUSDT | 13% | 9% | 0% | 25% |  |
| FILUSDT | 11% | 9% | 25% | 0% |  |
| APTUSDT | 10% | 10% | 0% | 24% |  |
| LTCUSDT | 10% | 9% | 25% | 0% |  |
| TRXUSDT | 9% | 8% | 0% | 21% |  |
| BTCUSDT | 9% | 8% | 0% | 23% |  |
| AVAXUSDT | 9% | 8% | 0% | 18% |  |
| DOTUSDT | 9% | 8% | 24% | 0% |  |
| ETCUSDT | 9% | 9% | 24% | 0% |  |
| 1000PEPEUSDT | 9% | 8% | 23% | 0% |  |
| NEARUSDT | 9% | 9% | 0% | 24% |  |
| SUIUSDT | 9% | 8% | 0% | 21% |  |
| ETHUSDT | 9% | 8% | 0% | 22% |  |
| AAVEUSDT | 9% | 8% | 0% | 21% |  |
| OPUSDT | 9% | 8% | 0% | 19% |  |
| XRPUSDT | 9% | 8% | 0% | 21% |  |
| XLMUSDT | 8% | 8% | 0% | 20% |  |
| SEIUSDT | 8% | 8% | 0% | 22% |  |
| BNBUSDT | 8% | 8% | 0% | 19% |  |
| ADAUSDT | 8% | 8% | 0% | 18% |  |
| WIFUSDT | 8% | 7% | 0% | 18% |  |
| LINKUSDT | 8% | 8% | 0% | 21% |  |
| INJUSDT | 8% | 8% | 0% | 21% |  |
| ATOMUSDT | 8% | 8% | 24% | 0% |  |
| BCHUSDT | 8% | 8% | 0% | 21% |  |
| HBARUSDT | 8% | 7% | 0% | 19% |  |
| UNIUSDT | 8% | 8% | 0% | 22% |  |
| SOLUSDT | 8% | 8% | 0% | 18% |  |
| DOGEUSDT | 8% | 8% | 0% | 18% |  |
| ARBUSDT | 7% | 6% | 0% | 18% |  |
