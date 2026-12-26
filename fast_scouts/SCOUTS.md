# Fast scouts (15-minute candles, 4-hour horizon) — forward record

Updated 2026-12-26 14:01 UTC. Predictions so far: 5681; scored (horizon passed): 5561. Current models trained to 2026-11-03; historical rows may use earlier models. Every prediction is written before its outcome is known. Information only: no bot trades these.


Prospective paper markouts: prospective_fastup_summary.json (separate hashed model cohorts; no real fills).
| Scout | forward AUC | flagged calls | hit rate when flagged | base rate | paper P&L of flags after costs |
|---|---|---|---|---|---|
| UpScout | 0.624 | 82 | 46.3% | 11.6% | +73 bp/trade |
| DownScout | 0.654 | 87 | 33.3% | 16.9% | -55 bp/trade |

Skill is real only if forward AUC stays above 0.55 and flagged hit rates stay above the base rate over hundreds of scored calls (history: UpScout AUC 0.61, DownScout 0.57 in 2025–26).

## Latest call (2026-12-26T13:45 UTC)

| coin | P(up move 4h) | P(down move 4h) | P(trend turns up) | P(trend turns down) | flags |
|---|---|---|---|---|---|
| TRXUSDT | 19% | 9% | 30% | 0% |  |
| AVAXUSDT | 18% | 12% | 0% | 26% |  |
| XRPUSDT | 17% | 8% | 0% | 19% |  |
| BTCUSDT | 16% | 8% | 0% | 17% |  |
| SOLUSDT | 15% | 8% | 0% | 18% |  |
| XLMUSDT | 15% | 9% | 0% | 21% |  |
| APTUSDT | 15% | 11% | 0% | 20% |  |
| HBARUSDT | 15% | 9% | 0% | 22% |  |
| AAVEUSDT | 15% | 10% | 29% | 0% |  |
| ETHUSDT | 15% | 7% | 0% | 17% |  |
| BNBUSDT | 14% | 7% | 0% | 17% |  |
| OPUSDT | 14% | 8% | 0% | 19% |  |
| LTCUSDT | 14% | 8% | 0% | 19% |  |
| BCHUSDT | 14% | 7% | 0% | 17% |  |
| ETCUSDT | 14% | 9% | 0% | 17% |  |
| UNIUSDT | 13% | 7% | 0% | 18% |  |
| SUIUSDT | 13% | 10% | 23% | 0% |  |
| WIFUSDT | 13% | 8% | 0% | 20% |  |
| LINKUSDT | 13% | 8% | 0% | 19% |  |
| 1000PEPEUSDT | 13% | 8% | 26% | 0% |  |
| INJUSDT | 13% | 9% | 25% | 0% |  |
| DOTUSDT | 12% | 11% | 0% | 22% |  |
| SEIUSDT | 12% | 8% | 0% | 18% |  |
| FILUSDT | 12% | 7% | 0% | 18% |  |
| ADAUSDT | 12% | 8% | 0% | 18% |  |
| NEARUSDT | 12% | 8% | 24% | 0% |  |
| DOGEUSDT | 12% | 7% | 0% | 17% |  |
| ARBUSDT | 11% | 7% | 0% | 19% |  |
| ATOMUSDT | 11% | 6% | 0% | 18% |  |
| TIAUSDT | 10% | 7% | 0% | 18% |  |
