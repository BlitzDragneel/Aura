# Fast scouts (15-minute candles, 4-hour horizon) — forward record

Updated 2026-12-27 03:01 UTC. Predictions so far: 6161; scored (horizon passed): 6011. Current models trained to 2026-11-03; historical rows may use earlier models. Every prediction is written before its outcome is known. Information only: no bot trades these.


Prospective paper markouts: prospective_fastup_summary.json (separate hashed model cohorts; no real fills).
| Scout | forward AUC | flagged calls | hit rate when flagged | base rate | paper P&L of flags after costs |
|---|---|---|---|---|---|
| UpScout | 0.635 | 82 | 46.3% | 10.8% | +73 bp/trade |
| DownScout | 0.666 | 87 | 33.3% | 16.0% | -55 bp/trade |

Skill is real only if forward AUC stays above 0.55 and flagged hit rates stay above the base rate over hundreds of scored calls (history: UpScout AUC 0.61, DownScout 0.57 in 2025–26).

## Latest call (2026-12-27T02:45 UTC)

| coin | P(up move 4h) | P(down move 4h) | P(trend turns up) | P(trend turns down) | flags |
|---|---|---|---|---|---|
| TRXUSDT | 12% | 9% | 0% | 22% |  |
| 1000PEPEUSDT | 11% | 10% | 31% | 0% |  |
| AVAXUSDT | 10% | 8% | 29% | 0% |  |
| UNIUSDT | 10% | 10% | 27% | 0% |  |
| ATOMUSDT | 10% | 10% | 30% | 0% |  |
| SUIUSDT | 10% | 8% | 30% | 0% |  |
| ADAUSDT | 9% | 7% | 28% | 0% |  |
| DOGEUSDT | 9% | 8% | 27% | 0% |  |
| WIFUSDT | 9% | 8% | 29% | 0% |  |
| SEIUSDT | 9% | 10% | 26% | 0% |  |
| XLMUSDT | 9% | 8% | 28% | 0% |  |
| DOTUSDT | 8% | 7% | 26% | 0% |  |
| AAVEUSDT | 8% | 9% | 24% | 0% |  |
| APTUSDT | 8% | 8% | 28% | 0% |  |
| OPUSDT | 8% | 7% | 28% | 0% |  |
| ETCUSDT | 8% | 8% | 28% | 0% |  |
| SOLUSDT | 8% | 8% | 26% | 0% |  |
| HBARUSDT | 8% | 9% | 24% | 0% |  |
| NEARUSDT | 8% | 8% | 24% | 0% |  |
| BNBUSDT | 8% | 7% | 19% | 0% |  |
| XRPUSDT | 8% | 8% | 23% | 0% |  |
| ARBUSDT | 7% | 8% | 28% | 0% |  |
| FILUSDT | 7% | 7% | 24% | 0% |  |
| LTCUSDT | 7% | 7% | 23% | 0% |  |
| TIAUSDT | 7% | 7% | 21% | 0% |  |
| INJUSDT | 7% | 8% | 24% | 0% |  |
| BTCUSDT | 7% | 6% | 20% | 0% |  |
| LINKUSDT | 7% | 7% | 23% | 0% |  |
| BCHUSDT | 6% | 7% | 21% | 0% |  |
| ETHUSDT | 6% | 6% | 0% | 18% |  |
