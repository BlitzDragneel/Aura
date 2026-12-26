# Fast scouts (15-minute candles, 4-hour horizon) — forward record

Updated 2026-12-26 15:01 UTC. Predictions so far: 5711; scored (horizon passed): 5591. Current models trained to 2026-11-03; historical rows may use earlier models. Every prediction is written before its outcome is known. Information only: no bot trades these.


Prospective paper markouts: prospective_fastup_summary.json (separate hashed model cohorts; no real fills).
| Scout | forward AUC | flagged calls | hit rate when flagged | base rate | paper P&L of flags after costs |
|---|---|---|---|---|---|
| UpScout | 0.625 | 82 | 46.3% | 11.6% | +73 bp/trade |
| DownScout | 0.654 | 87 | 33.3% | 16.8% | -55 bp/trade |

Skill is real only if forward AUC stays above 0.55 and flagged hit rates stay above the base rate over hundreds of scored calls (history: UpScout AUC 0.61, DownScout 0.57 in 2025–26).

## Latest call (2026-12-26T14:45 UTC)

| coin | P(up move 4h) | P(down move 4h) | P(trend turns up) | P(trend turns down) | flags |
|---|---|---|---|---|---|
| HBARUSDT | 14% | 8% | 0% | 25% |  |
| XLMUSDT | 13% | 8% | 0% | 23% |  |
| TRXUSDT | 12% | 7% | 0% | 19% |  |
| AVAXUSDT | 12% | 9% | 21% | 0% |  |
| LTCUSDT | 11% | 7% | 0% | 20% |  |
| INJUSDT | 10% | 7% | 0% | 24% |  |
| SEIUSDT | 10% | 7% | 21% | 0% |  |
| XRPUSDT | 10% | 6% | 0% | 18% |  |
| WIFUSDT | 9% | 8% | 19% | 0% |  |
| ADAUSDT | 9% | 7% | 22% | 0% |  |
| AAVEUSDT | 9% | 6% | 0% | 19% |  |
| NEARUSDT | 9% | 6% | 19% | 0% |  |
| BTCUSDT | 9% | 6% | 0% | 18% |  |
| BNBUSDT | 9% | 6% | 0% | 17% |  |
| APTUSDT | 9% | 8% | 0% | 20% |  |
| ARBUSDT | 8% | 6% | 0% | 19% |  |
| DOTUSDT | 8% | 8% | 0% | 20% |  |
| LINKUSDT | 8% | 6% | 0% | 19% |  |
| OPUSDT | 8% | 6% | 0% | 20% |  |
| SUIUSDT | 8% | 9% | 20% | 0% |  |
| ETHUSDT | 8% | 6% | 0% | 17% |  |
| BCHUSDT | 8% | 6% | 0% | 18% |  |
| UNIUSDT | 8% | 6% | 0% | 19% |  |
| TIAUSDT | 7% | 6% | 0% | 18% |  |
| ETCUSDT | 7% | 7% | 0% | 19% |  |
| ATOMUSDT | 7% | 6% | 0% | 18% |  |
| FILUSDT | 7% | 6% | 0% | 18% |  |
| SOLUSDT | 7% | 6% | 0% | 17% |  |
| 1000PEPEUSDT | 6% | 6% | 0% | 18% |  |
| DOGEUSDT | 6% | 6% | 0% | 19% |  |
