# Fast scouts (15-minute candles, 4-hour horizon) — forward record

Updated 2026-12-25 16:01 UTC. Predictions so far: 4901; scored (horizon passed): 4781. Current models trained to 2026-11-03; historical rows may use earlier models. Every prediction is written before its outcome is known. Information only: no bot trades these.


Prospective paper markouts: prospective_fastup_summary.json (separate hashed model cohorts; no real fills).
| Scout | forward AUC | flagged calls | hit rate when flagged | base rate | paper P&L of flags after costs |
|---|---|---|---|---|---|
| UpScout | 0.609 | 82 | 46.3% | 13.0% | +73 bp/trade |
| DownScout | 0.654 | 87 | 33.3% | 16.7% | -55 bp/trade |

Skill is real only if forward AUC stays above 0.55 and flagged hit rates stay above the base rate over hundreds of scored calls (history: UpScout AUC 0.61, DownScout 0.57 in 2025–26).

## Latest call (2026-12-25T15:45 UTC)

| coin | P(up move 4h) | P(down move 4h) | P(trend turns up) | P(trend turns down) | flags |
|---|---|---|---|---|---|
| TIAUSDT | 12% | 13% | 24% | 0% |  |
| DOGEUSDT | 12% | 12% | 22% | 0% |  |
| DOTUSDT | 12% | 13% | 25% | 0% |  |
| WIFUSDT | 11% | 12% | 22% | 0% |  |
| TRXUSDT | 11% | 9% | 26% | 0% |  |
| SOLUSDT | 11% | 12% | 23% | 0% |  |
| ETCUSDT | 11% | 12% | 23% | 0% |  |
| BTCUSDT | 11% | 10% | 22% | 0% |  |
| ETHUSDT | 11% | 12% | 22% | 0% |  |
| AVAXUSDT | 11% | 12% | 23% | 0% |  |
| SUIUSDT | 10% | 11% | 23% | 0% |  |
| 1000PEPEUSDT | 10% | 11% | 22% | 0% |  |
| HBARUSDT | 10% | 12% | 24% | 0% |  |
| ATOMUSDT | 10% | 11% | 23% | 0% |  |
| BNBUSDT | 10% | 10% | 22% | 0% |  |
| LINKUSDT | 10% | 11% | 22% | 0% |  |
| SEIUSDT | 9% | 10% | 23% | 0% |  |
| ARBUSDT | 9% | 10% | 23% | 0% |  |
| LTCUSDT | 9% | 10% | 24% | 0% |  |
| FILUSDT | 9% | 11% | 21% | 0% |  |
| BCHUSDT | 9% | 10% | 21% | 0% |  |
| XRPUSDT | 9% | 9% | 21% | 0% |  |
| AAVEUSDT | 8% | 10% | 21% | 0% |  |
| INJUSDT | 8% | 9% | 20% | 0% |  |
| NEARUSDT | 8% | 8% | 22% | 0% |  |
| UNIUSDT | 8% | 9% | 21% | 0% |  |
| ADAUSDT | 8% | 8% | 21% | 0% |  |
| OPUSDT | 8% | 9% | 21% | 0% |  |
| XLMUSDT | 8% | 8% | 22% | 0% |  |
| APTUSDT | 7% | 8% | 20% | 0% |  |
