# Fast scouts (15-minute candles, 4-hour horizon) — forward record

Updated 2026-12-25 21:01 UTC. Predictions so far: 5081; scored (horizon passed): 4961. Current models trained to 2026-11-03; historical rows may use earlier models. Every prediction is written before its outcome is known. Information only: no bot trades these.


Prospective paper markouts: prospective_fastup_summary.json (separate hashed model cohorts; no real fills).
| Scout | forward AUC | flagged calls | hit rate when flagged | base rate | paper P&L of flags after costs |
|---|---|---|---|---|---|
| UpScout | 0.609 | 82 | 46.3% | 12.5% | +73 bp/trade |
| DownScout | 0.662 | 87 | 33.3% | 16.9% | -55 bp/trade |

Skill is real only if forward AUC stays above 0.55 and flagged hit rates stay above the base rate over hundreds of scored calls (history: UpScout AUC 0.61, DownScout 0.57 in 2025–26).

## Latest call (2026-12-25T20:45 UTC)

| coin | P(up move 4h) | P(down move 4h) | P(trend turns up) | P(trend turns down) | flags |
|---|---|---|---|---|---|
| TRXUSDT | 13% | 8% | 0% | 20% |  |
| LTCUSDT | 10% | 7% | 31% | 0% |  |
| INJUSDT | 9% | 6% | 26% | 0% |  |
| FILUSDT | 9% | 6% | 28% | 0% |  |
| TIAUSDT | 9% | 5% | 0% | 16% |  |
| ATOMUSDT | 8% | 6% | 24% | 0% |  |
| 1000PEPEUSDT | 7% | 5% | 25% | 0% |  |
| ETCUSDT | 7% | 6% | 25% | 0% |  |
| DOGEUSDT | 7% | 6% | 22% | 0% |  |
| SEIUSDT | 7% | 5% | 0% | 15% |  |
| OPUSDT | 7% | 5% | 24% | 0% |  |
| APTUSDT | 7% | 5% | 18% | 0% |  |
| LINKUSDT | 7% | 5% | 0% | 15% |  |
| BCHUSDT | 7% | 5% | 0% | 15% |  |
| SUIUSDT | 7% | 5% | 23% | 0% |  |
| DOTUSDT | 7% | 5% | 24% | 0% |  |
| AAVEUSDT | 6% | 4% | 22% | 0% |  |
| SOLUSDT | 6% | 5% | 0% | 13% |  |
| XRPUSDT | 6% | 5% | 0% | 15% |  |
| WIFUSDT | 6% | 4% | 0% | 14% |  |
| BNBUSDT | 6% | 4% | 20% | 0% |  |
| ADAUSDT | 6% | 5% | 22% | 0% |  |
| XLMUSDT | 6% | 4% | 21% | 0% |  |
| NEARUSDT | 6% | 4% | 21% | 0% |  |
| AVAXUSDT | 6% | 4% | 21% | 0% |  |
| ARBUSDT | 6% | 4% | 0% | 13% |  |
| BTCUSDT | 5% | 4% | 20% | 0% |  |
| UNIUSDT | 5% | 4% | 20% | 0% |  |
| ETHUSDT | 5% | 3% | 0% | 11% |  |
| HBARUSDT | 5% | 4% | 0% | 12% |  |
