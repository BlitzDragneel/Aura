# Fast scouts (15-minute candles, 4-hour horizon) — forward record

Updated 2026-12-26 20:01 UTC. Predictions so far: 5891; scored (horizon passed): 5741. Current models trained to 2026-11-03; historical rows may use earlier models. Every prediction is written before its outcome is known. Information only: no bot trades these.


Prospective paper markouts: prospective_fastup_summary.json (separate hashed model cohorts; no real fills).
| Scout | forward AUC | flagged calls | hit rate when flagged | base rate | paper P&L of flags after costs |
|---|---|---|---|---|---|
| UpScout | 0.626 | 82 | 46.3% | 11.3% | +73 bp/trade |
| DownScout | 0.659 | 87 | 33.3% | 16.4% | -55 bp/trade |

Skill is real only if forward AUC stays above 0.55 and flagged hit rates stay above the base rate over hundreds of scored calls (history: UpScout AUC 0.61, DownScout 0.57 in 2025–26).

## Latest call (2026-12-26T19:45 UTC)

| coin | P(up move 4h) | P(down move 4h) | P(trend turns up) | P(trend turns down) | flags |
|---|---|---|---|---|---|
| TRXUSDT | 11% | 7% | 29% | 0% |  |
| ATOMUSDT | 10% | 8% | 27% | 0% |  |
| SEIUSDT | 9% | 8% | 22% | 0% |  |
| UNIUSDT | 9% | 6% | 0% | 19% |  |
| INJUSDT | 8% | 6% | 0% | 19% |  |
| ETCUSDT | 8% | 7% | 0% | 23% |  |
| APTUSDT | 8% | 6% | 0% | 22% |  |
| HBARUSDT | 8% | 7% | 0% | 19% |  |
| NEARUSDT | 7% | 6% | 0% | 20% |  |
| FILUSDT | 7% | 6% | 23% | 0% |  |
| OPUSDT | 7% | 6% | 20% | 0% |  |
| ADAUSDT | 7% | 7% | 0% | 19% |  |
| SUIUSDT | 7% | 7% | 0% | 19% |  |
| AVAXUSDT | 7% | 8% | 0% | 18% |  |
| WIFUSDT | 6% | 6% | 0% | 19% |  |
| SOLUSDT | 6% | 6% | 0% | 19% |  |
| TIAUSDT | 6% | 6% | 19% | 0% |  |
| LINKUSDT | 6% | 6% | 0% | 18% |  |
| XLMUSDT | 6% | 7% | 0% | 20% |  |
| XRPUSDT | 6% | 6% | 0% | 18% |  |
| DOTUSDT | 6% | 7% | 20% | 0% |  |
| BNBUSDT | 6% | 6% | 0% | 18% |  |
| ARBUSDT | 6% | 6% | 19% | 0% |  |
| AAVEUSDT | 6% | 6% | 0% | 17% |  |
| DOGEUSDT | 6% | 6% | 19% | 0% |  |
| ETHUSDT | 6% | 6% | 0% | 18% |  |
| BCHUSDT | 6% | 5% | 0% | 17% |  |
| BTCUSDT | 5% | 6% | 0% | 18% |  |
| LTCUSDT | 5% | 6% | 0% | 19% |  |
| 1000PEPEUSDT | 5% | 6% | 17% | 0% |  |
