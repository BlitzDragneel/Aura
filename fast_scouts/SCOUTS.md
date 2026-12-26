# Fast scouts (15-minute candles, 4-hour horizon) — forward record

Updated 2026-12-26 03:01 UTC. Predictions so far: 5321; scored (horizon passed): 5171. Current models trained to 2026-11-03; historical rows may use earlier models. Every prediction is written before its outcome is known. Information only: no bot trades these.


Prospective paper markouts: prospective_fastup_summary.json (separate hashed model cohorts; no real fills).
| Scout | forward AUC | flagged calls | hit rate when flagged | base rate | paper P&L of flags after costs |
|---|---|---|---|---|---|
| UpScout | 0.608 | 82 | 46.3% | 12.4% | +73 bp/trade |
| DownScout | 0.676 | 87 | 33.3% | 16.2% | -55 bp/trade |

Skill is real only if forward AUC stays above 0.55 and flagged hit rates stay above the base rate over hundreds of scored calls (history: UpScout AUC 0.61, DownScout 0.57 in 2025–26).

## Latest call (2026-12-26T02:45 UTC)

| coin | P(up move 4h) | P(down move 4h) | P(trend turns up) | P(trend turns down) | flags |
|---|---|---|---|---|---|
| DOGEUSDT | 11% | 11% | 24% | 0% |  |
| UNIUSDT | 11% | 12% | 0% | 25% |  |
| FILUSDT | 10% | 11% | 0% | 21% |  |
| TIAUSDT | 10% | 8% | 23% | 0% |  |
| NEARUSDT | 10% | 8% | 0% | 22% |  |
| AVAXUSDT | 10% | 12% | 26% | 0% |  |
| DOTUSDT | 10% | 9% | 25% | 0% |  |
| ETHUSDT | 10% | 11% | 25% | 0% |  |
| LINKUSDT | 10% | 10% | 24% | 0% |  |
| INJUSDT | 10% | 7% | 0% | 21% |  |
| BCHUSDT | 10% | 10% | 24% | 0% |  |
| BNBUSDT | 10% | 10% | 25% | 0% |  |
| ETCUSDT | 10% | 11% | 24% | 0% |  |
| XLMUSDT | 9% | 9% | 0% | 21% |  |
| 1000PEPEUSDT | 9% | 8% | 0% | 24% |  |
| SUIUSDT | 9% | 10% | 25% | 0% |  |
| ARBUSDT | 9% | 8% | 0% | 22% |  |
| WIFUSDT | 9% | 9% | 24% | 0% |  |
| HBARUSDT | 9% | 9% | 0% | 23% |  |
| SOLUSDT | 9% | 10% | 22% | 0% |  |
| ADAUSDT | 8% | 7% | 0% | 19% |  |
| BTCUSDT | 8% | 9% | 23% | 0% |  |
| OPUSDT | 8% | 8% | 0% | 18% |  |
| LTCUSDT | 8% | 7% | 21% | 0% |  |
| SEIUSDT | 8% | 7% | 21% | 0% |  |
| XRPUSDT | 8% | 8% | 21% | 0% |  |
| ATOMUSDT | 8% | 7% | 0% | 19% |  |
| AAVEUSDT | 7% | 7% | 20% | 0% |  |
| APTUSDT | 7% | 7% | 0% | 18% |  |
| TRXUSDT | 7% | 4% | 0% | 14% |  |
