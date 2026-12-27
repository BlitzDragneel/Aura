# Fast scouts (15-minute candles, 4-hour horizon) — forward record

Updated 2026-12-27 02:26 UTC. Predictions so far: 6131; scored (horizon passed): 5951. Current models trained to 2026-11-03; historical rows may use earlier models. Every prediction is written before its outcome is known. Information only: no bot trades these.


Prospective paper markouts: prospective_fastup_summary.json (separate hashed model cohorts; no real fills).
| Scout | forward AUC | flagged calls | hit rate when flagged | base rate | paper P&L of flags after costs |
|---|---|---|---|---|---|
| UpScout | 0.634 | 82 | 46.3% | 10.9% | +73 bp/trade |
| DownScout | 0.667 | 87 | 33.3% | 15.9% | -55 bp/trade |

Skill is real only if forward AUC stays above 0.55 and flagged hit rates stay above the base rate over hundreds of scored calls (history: UpScout AUC 0.61, DownScout 0.57 in 2025–26).

## Latest call (2026-12-27T02:00 UTC)

| coin | P(up move 4h) | P(down move 4h) | P(trend turns up) | P(trend turns down) | flags |
|---|---|---|---|---|---|
| 1000PEPEUSDT | 17% | 12% | 34% | 0% |  |
| TRXUSDT | 15% | 11% | 0% | 24% |  |
| SEIUSDT | 13% | 12% | 31% | 0% |  |
| ATOMUSDT | 13% | 12% | 30% | 0% |  |
| DOGEUSDT | 13% | 10% | 31% | 0% |  |
| SUIUSDT | 11% | 9% | 31% | 0% |  |
| ADAUSDT | 11% | 9% | 30% | 0% |  |
| WIFUSDT | 11% | 8% | 31% | 0% |  |
| ETCUSDT | 11% | 11% | 30% | 0% |  |
| UNIUSDT | 10% | 9% | 24% | 0% |  |
| OPUSDT | 10% | 8% | 28% | 0% |  |
| HBARUSDT | 10% | 10% | 25% | 0% |  |
| SOLUSDT | 9% | 8% | 26% | 0% |  |
| APTUSDT | 9% | 7% | 28% | 0% |  |
| LTCUSDT | 9% | 8% | 29% | 0% |  |
| DOTUSDT | 9% | 8% | 29% | 0% |  |
| ARBUSDT | 9% | 8% | 26% | 0% |  |
| FILUSDT | 9% | 7% | 27% | 0% |  |
| XLMUSDT | 9% | 7% | 27% | 0% |  |
| NEARUSDT | 9% | 8% | 25% | 0% |  |
| AVAXUSDT | 9% | 8% | 26% | 0% |  |
| INJUSDT | 8% | 8% | 26% | 0% |  |
| AAVEUSDT | 8% | 7% | 0% | 21% |  |
| XRPUSDT | 8% | 8% | 24% | 0% |  |
| BNBUSDT | 8% | 7% | 0% | 20% |  |
| TIAUSDT | 8% | 7% | 22% | 0% |  |
| LINKUSDT | 7% | 6% | 23% | 0% |  |
| BTCUSDT | 7% | 7% | 0% | 22% |  |
| ETHUSDT | 7% | 6% | 0% | 18% |  |
| BCHUSDT | 6% | 6% | 21% | 0% |  |
