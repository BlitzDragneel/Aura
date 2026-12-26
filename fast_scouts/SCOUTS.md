# Fast scouts (15-minute candles, 4-hour horizon) — forward record

Updated 2026-12-26 18:01 UTC. Predictions so far: 5801; scored (horizon passed): 5681. Current models trained to 2026-11-03; historical rows may use earlier models. Every prediction is written before its outcome is known. Information only: no bot trades these.


Prospective paper markouts: prospective_fastup_summary.json (separate hashed model cohorts; no real fills).
| Scout | forward AUC | flagged calls | hit rate when flagged | base rate | paper P&L of flags after costs |
|---|---|---|---|---|---|
| UpScout | 0.624 | 82 | 46.3% | 11.4% | +73 bp/trade |
| DownScout | 0.656 | 87 | 33.3% | 16.6% | -55 bp/trade |

Skill is real only if forward AUC stays above 0.55 and flagged hit rates stay above the base rate over hundreds of scored calls (history: UpScout AUC 0.61, DownScout 0.57 in 2025–26).

## Latest call (2026-12-26T17:45 UTC)

| coin | P(up move 4h) | P(down move 4h) | P(trend turns up) | P(trend turns down) | flags |
|---|---|---|---|---|---|
| UNIUSDT | 9% | 6% | 0% | 17% |  |
| HBARUSDT | 9% | 8% | 23% | 0% |  |
| WIFUSDT | 8% | 8% | 22% | 0% |  |
| AVAXUSDT | 8% | 8% | 0% | 15% |  |
| APTUSDT | 8% | 8% | 24% | 0% |  |
| FILUSDT | 8% | 7% | 24% | 0% |  |
| TRXUSDT | 8% | 6% | 23% | 0% |  |
| DOTUSDT | 7% | 8% | 0% | 17% |  |
| OPUSDT | 7% | 7% | 24% | 0% |  |
| SUIUSDT | 6% | 7% | 20% | 0% |  |
| ATOMUSDT | 6% | 7% | 21% | 0% |  |
| AAVEUSDT | 6% | 6% | 0% | 17% |  |
| ADAUSDT | 6% | 6% | 0% | 16% |  |
| LTCUSDT | 6% | 6% | 21% | 0% |  |
| TIAUSDT | 6% | 6% | 21% | 0% |  |
| INJUSDT | 6% | 6% | 0% | 16% |  |
| ETCUSDT | 6% | 6% | 20% | 0% |  |
| XLMUSDT | 6% | 8% | 19% | 0% |  |
| NEARUSDT | 6% | 5% | 19% | 0% |  |
| SEIUSDT | 6% | 7% | 22% | 0% |  |
| SOLUSDT | 6% | 6% | 17% | 0% |  |
| XRPUSDT | 6% | 6% | 17% | 0% |  |
| BNBUSDT | 6% | 5% | 0% | 14% |  |
| ETHUSDT | 6% | 5% | 0% | 15% |  |
| ARBUSDT | 6% | 6% | 20% | 0% |  |
| BCHUSDT | 5% | 5% | 0% | 15% |  |
| LINKUSDT | 5% | 6% | 19% | 0% |  |
| DOGEUSDT | 5% | 6% | 20% | 0% |  |
| BTCUSDT | 5% | 5% | 0% | 14% |  |
| 1000PEPEUSDT | 4% | 5% | 15% | 0% |  |
