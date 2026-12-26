# Fast scouts (15-minute candles, 4-hour horizon) — forward record

Updated 2026-12-26 13:01 UTC. Predictions so far: 5651; scored (horizon passed): 5531. Current models trained to 2026-11-03; historical rows may use earlier models. Every prediction is written before its outcome is known. Information only: no bot trades these.


Prospective paper markouts: prospective_fastup_summary.json (separate hashed model cohorts; no real fills).
| Scout | forward AUC | flagged calls | hit rate when flagged | base rate | paper P&L of flags after costs |
|---|---|---|---|---|---|
| UpScout | 0.625 | 82 | 46.3% | 11.6% | +73 bp/trade |
| DownScout | 0.653 | 87 | 33.3% | 17.0% | -55 bp/trade |

Skill is real only if forward AUC stays above 0.55 and flagged hit rates stay above the base rate over hundreds of scored calls (history: UpScout AUC 0.61, DownScout 0.57 in 2025–26).

## Latest call (2026-12-26T12:45 UTC)

| coin | P(up move 4h) | P(down move 4h) | P(trend turns up) | P(trend turns down) | flags |
|---|---|---|---|---|---|
| TRXUSDT | 17% | 11% | 34% | 0% |  |
| BTCUSDT | 13% | 8% | 0% | 20% |  |
| BCHUSDT | 13% | 10% | 26% | 0% |  |
| APTUSDT | 13% | 14% | 0% | 30% |  |
| XRPUSDT | 13% | 8% | 21% | 0% |  |
| AVAXUSDT | 12% | 13% | 26% | 0% |  |
| AAVEUSDT | 12% | 11% | 24% | 0% |  |
| BNBUSDT | 12% | 8% | 0% | 20% |  |
| SUIUSDT | 12% | 14% | 25% | 0% |  |
| LINKUSDT | 11% | 10% | 0% | 22% |  |
| ETHUSDT | 11% | 9% | 0% | 20% |  |
| HBARUSDT | 11% | 12% | 23% | 0% |  |
| LTCUSDT | 11% | 8% | 0% | 20% |  |
| NEARUSDT | 10% | 9% | 22% | 0% |  |
| INJUSDT | 10% | 14% | 25% | 0% |  |
| FILUSDT | 10% | 9% | 0% | 22% |  |
| DOTUSDT | 10% | 12% | 0% | 31% |  |
| SOLUSDT | 10% | 9% | 21% | 0% |  |
| ADAUSDT | 10% | 10% | 21% | 0% |  |
| SEIUSDT | 10% | 9% | 0% | 28% |  |
| OPUSDT | 10% | 9% | 0% | 25% |  |
| ETCUSDT | 9% | 8% | 0% | 20% |  |
| UNIUSDT | 9% | 8% | 0% | 20% |  |
| DOGEUSDT | 9% | 9% | 21% | 0% |  |
| 1000PEPEUSDT | 9% | 9% | 22% | 0% |  |
| WIFUSDT | 9% | 8% | 20% | 0% |  |
| ARBUSDT | 8% | 7% | 0% | 22% |  |
| ATOMUSDT | 8% | 8% | 21% | 0% |  |
| XLMUSDT | 8% | 8% | 0% | 20% |  |
| TIAUSDT | 8% | 6% | 17% | 0% |  |
