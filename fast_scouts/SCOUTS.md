# Fast scouts (15-minute candles, 4-hour horizon) — forward record

Updated 2026-12-26 09:01 UTC. Predictions so far: 5531; scored (horizon passed): 5381. Current models trained to 2026-11-03; historical rows may use earlier models. Every prediction is written before its outcome is known. Information only: no bot trades these.


Prospective paper markouts: prospective_fastup_summary.json (separate hashed model cohorts; no real fills).
| Scout | forward AUC | flagged calls | hit rate when flagged | base rate | paper P&L of flags after costs |
|---|---|---|---|---|---|
| UpScout | 0.616 | 82 | 46.3% | 11.9% | +73 bp/trade |
| DownScout | 0.645 | 87 | 33.3% | 17.4% | -55 bp/trade |

Skill is real only if forward AUC stays above 0.55 and flagged hit rates stay above the base rate over hundreds of scored calls (history: UpScout AUC 0.61, DownScout 0.57 in 2025–26).

## Latest call (2026-12-26T08:45 UTC)

| coin | P(up move 4h) | P(down move 4h) | P(trend turns up) | P(trend turns down) | flags |
|---|---|---|---|---|---|
| NEARUSDT | 8% | 6% | 23% | 0% |  |
| INJUSDT | 8% | 6% | 21% | 0% |  |
| DOTUSDT | 7% | 8% | 22% | 0% |  |
| TRXUSDT | 7% | 6% | 21% | 0% |  |
| ARBUSDT | 6% | 5% | 20% | 0% |  |
| APTUSDT | 6% | 7% | 20% | 0% |  |
| HBARUSDT | 6% | 6% | 0% | 23% |  |
| BNBUSDT | 6% | 6% | 0% | 18% |  |
| ATOMUSDT | 6% | 6% | 20% | 0% |  |
| OPUSDT | 6% | 6% | 20% | 0% |  |
| BCHUSDT | 6% | 5% | 0% | 20% |  |
| AVAXUSDT | 6% | 7% | 19% | 0% |  |
| TIAUSDT | 5% | 5% | 18% | 0% |  |
| AAVEUSDT | 5% | 5% | 0% | 19% |  |
| ADAUSDT | 5% | 6% | 0% | 23% |  |
| WIFUSDT | 5% | 6% | 19% | 0% |  |
| SUIUSDT | 5% | 5% | 16% | 0% |  |
| ETCUSDT | 5% | 7% | 16% | 0% |  |
| UNIUSDT | 5% | 5% | 0% | 19% |  |
| FILUSDT | 5% | 6% | 14% | 0% |  |
| LINKUSDT | 5% | 5% | 0% | 18% |  |
| XRPUSDT | 4% | 4% | 0% | 16% |  |
| ETHUSDT | 4% | 4% | 0% | 15% |  |
| SEIUSDT | 4% | 5% | 18% | 0% |  |
| SOLUSDT | 4% | 4% | 0% | 16% |  |
| LTCUSDT | 4% | 5% | 0% | 17% |  |
| BTCUSDT | 4% | 4% | 0% | 15% |  |
| DOGEUSDT | 4% | 4% | 0% | 15% |  |
| XLMUSDT | 3% | 4% | 13% | 0% |  |
| 1000PEPEUSDT | 3% | 4% | 0% | 14% |  |
