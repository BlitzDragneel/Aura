# Fast scouts (15-minute candles, 4-hour horizon) — forward record

Updated 2026-12-27 08:01 UTC. Predictions so far: 6311; scored (horizon passed): 6191. Current models trained to 2026-11-03; historical rows may use earlier models. Every prediction is written before its outcome is known. Information only: no bot trades these.


Prospective paper markouts: prospective_fastup_summary.json (separate hashed model cohorts; no real fills).
| Scout | forward AUC | flagged calls | hit rate when flagged | base rate | paper P&L of flags after costs |
|---|---|---|---|---|---|
| UpScout | 0.633 | 82 | 46.3% | 10.8% | +73 bp/trade |
| DownScout | 0.669 | 87 | 33.3% | 15.6% | -55 bp/trade |

Skill is real only if forward AUC stays above 0.55 and flagged hit rates stay above the base rate over hundreds of scored calls (history: UpScout AUC 0.61, DownScout 0.57 in 2025–26).

## Latest call (2026-12-27T07:45 UTC)

| coin | P(up move 4h) | P(down move 4h) | P(trend turns up) | P(trend turns down) | flags |
|---|---|---|---|---|---|
| UNIUSDT | 13% | 13% | 0% | 30% |  |
| BNBUSDT | 12% | 11% | 0% | 26% |  |
| ATOMUSDT | 11% | 11% | 0% | 26% |  |
| INJUSDT | 11% | 10% | 0% | 25% |  |
| AAVEUSDT | 11% | 9% | 0% | 25% |  |
| ETHUSDT | 10% | 11% | 0% | 26% |  |
| HBARUSDT | 10% | 10% | 0% | 25% |  |
| FILUSDT | 10% | 10% | 0% | 26% |  |
| WIFUSDT | 10% | 9% | 0% | 24% |  |
| BCHUSDT | 10% | 9% | 0% | 24% |  |
| LTCUSDT | 10% | 9% | 0% | 23% |  |
| SOLUSDT | 9% | 9% | 0% | 23% |  |
| XRPUSDT | 9% | 10% | 0% | 24% |  |
| SUIUSDT | 9% | 9% | 0% | 24% |  |
| BTCUSDT | 9% | 10% | 0% | 24% |  |
| ETCUSDT | 9% | 9% | 0% | 24% |  |
| APTUSDT | 9% | 9% | 0% | 23% |  |
| OPUSDT | 9% | 9% | 0% | 25% |  |
| DOGEUSDT | 9% | 9% | 0% | 23% |  |
| XLMUSDT | 9% | 9% | 0% | 25% |  |
| NEARUSDT | 9% | 9% | 0% | 25% |  |
| ADAUSDT | 8% | 9% | 0% | 23% |  |
| LINKUSDT | 8% | 8% | 0% | 23% |  |
| SEIUSDT | 8% | 9% | 0% | 22% |  |
| DOTUSDT | 8% | 9% | 0% | 26% |  |
| TIAUSDT | 8% | 8% | 0% | 23% |  |
| ARBUSDT | 8% | 9% | 0% | 23% |  |
| AVAXUSDT | 8% | 8% | 0% | 23% |  |
| 1000PEPEUSDT | 7% | 9% | 0% | 24% |  |
| TRXUSDT | 6% | 5% | 15% | 0% |  |
