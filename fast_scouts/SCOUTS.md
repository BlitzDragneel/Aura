# Fast scouts (15-minute candles, 4-hour horizon) — forward record

Updated 2026-12-27 02:01 UTC. Predictions so far: 6101; scored (horizon passed): 5951. Current models trained to 2026-11-03; historical rows may use earlier models. Every prediction is written before its outcome is known. Information only: no bot trades these.


Prospective paper markouts: prospective_fastup_summary.json (separate hashed model cohorts; no real fills).
| Scout | forward AUC | flagged calls | hit rate when flagged | base rate | paper P&L of flags after costs |
|---|---|---|---|---|---|
| UpScout | 0.634 | 82 | 46.3% | 10.9% | +73 bp/trade |
| DownScout | 0.667 | 87 | 33.3% | 15.9% | -55 bp/trade |

Skill is real only if forward AUC stays above 0.55 and flagged hit rates stay above the base rate over hundreds of scored calls (history: UpScout AUC 0.61, DownScout 0.57 in 2025–26).

## Latest call (2026-12-27T01:45 UTC)

| coin | P(up move 4h) | P(down move 4h) | P(trend turns up) | P(trend turns down) | flags |
|---|---|---|---|---|---|
| TRXUSDT | 15% | 9% | 0% | 23% |  |
| UNIUSDT | 10% | 9% | 24% | 0% |  |
| HBARUSDT | 10% | 10% | 22% | 0% |  |
| NEARUSDT | 9% | 8% | 22% | 0% |  |
| SUIUSDT | 8% | 7% | 27% | 0% |  |
| LTCUSDT | 8% | 7% | 0% | 19% |  |
| AVAXUSDT | 8% | 7% | 22% | 21% |  |
| AAVEUSDT | 8% | 6% | 0% | 19% |  |
| ETCUSDT | 8% | 8% | 24% | 0% |  |
| WIFUSDT | 8% | 7% | 24% | 0% |  |
| OPUSDT | 8% | 6% | 23% | 0% |  |
| ARBUSDT | 8% | 7% | 24% | 0% |  |
| SEIUSDT | 7% | 7% | 23% | 0% |  |
| ADAUSDT | 7% | 7% | 23% | 0% |  |
| BNBUSDT | 7% | 6% | 0% | 18% |  |
| ATOMUSDT | 7% | 8% | 23% | 0% |  |
| SOLUSDT | 7% | 7% | 23% | 0% |  |
| APTUSDT | 7% | 6% | 23% | 0% |  |
| INJUSDT | 7% | 7% | 22% | 0% |  |
| DOGEUSDT | 7% | 7% | 25% | 0% |  |
| XLMUSDT | 7% | 6% | 20% | 0% |  |
| TIAUSDT | 7% | 6% | 20% | 0% |  |
| FILUSDT | 7% | 6% | 23% | 0% |  |
| LINKUSDT | 7% | 6% | 20% | 0% |  |
| BTCUSDT | 7% | 6% | 0% | 19% |  |
| XRPUSDT | 7% | 6% | 20% | 0% |  |
| ETHUSDT | 6% | 6% | 0% | 18% |  |
| BCHUSDT | 6% | 5% | 19% | 0% |  |
| DOTUSDT | 6% | 6% | 21% | 0% |  |
| 1000PEPEUSDT | 6% | 6% | 20% | 0% |  |
