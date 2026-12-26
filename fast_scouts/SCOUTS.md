# Fast scouts (15-minute candles, 4-hour horizon) — forward record

Updated 2026-12-26 07:01 UTC. Predictions so far: 5441; scored (horizon passed): 5321. Current models trained to 2026-11-03; historical rows may use earlier models. Every prediction is written before its outcome is known. Information only: no bot trades these.


Prospective paper markouts: prospective_fastup_summary.json (separate hashed model cohorts; no real fills).
| Scout | forward AUC | flagged calls | hit rate when flagged | base rate | paper P&L of flags after costs |
|---|---|---|---|---|---|
| UpScout | 0.613 | 82 | 46.3% | 12.1% | +73 bp/trade |
| DownScout | 0.643 | 87 | 33.3% | 17.5% | -55 bp/trade |

Skill is real only if forward AUC stays above 0.55 and flagged hit rates stay above the base rate over hundreds of scored calls (history: UpScout AUC 0.61, DownScout 0.57 in 2025–26).

## Latest call (2026-12-26T06:45 UTC)

| coin | P(up move 4h) | P(down move 4h) | P(trend turns up) | P(trend turns down) | flags |
|---|---|---|---|---|---|
| TRXUSDT | 9% | 7% | 0% | 17% |  |
| NEARUSDT | 8% | 7% | 0% | 20% |  |
| OPUSDT | 7% | 7% | 22% | 0% |  |
| TIAUSDT | 7% | 7% | 23% | 0% |  |
| BNBUSDT | 7% | 9% | 23% | 0% |  |
| LINKUSDT | 7% | 7% | 21% | 0% |  |
| ARBUSDT | 7% | 6% | 25% | 0% |  |
| HBARUSDT | 6% | 7% | 20% | 0% |  |
| INJUSDT | 6% | 6% | 23% | 0% |  |
| AVAXUSDT | 6% | 8% | 21% | 0% |  |
| ATOMUSDT | 6% | 6% | 22% | 0% |  |
| SEIUSDT | 6% | 6% | 22% | 0% |  |
| APTUSDT | 6% | 6% | 23% | 0% |  |
| ETCUSDT | 6% | 7% | 21% | 0% |  |
| ADAUSDT | 6% | 6% | 21% | 0% |  |
| UNIUSDT | 6% | 6% | 21% | 0% |  |
| DOTUSDT | 6% | 7% | 23% | 0% |  |
| WIFUSDT | 6% | 5% | 22% | 0% |  |
| SUIUSDT | 5% | 6% | 20% | 0% |  |
| FILUSDT | 5% | 6% | 21% | 0% |  |
| BCHUSDT | 5% | 6% | 20% | 0% |  |
| DOGEUSDT | 5% | 6% | 20% | 0% |  |
| BTCUSDT | 5% | 6% | 19% | 0% |  |
| ETHUSDT | 4% | 5% | 18% | 0% |  |
| AAVEUSDT | 4% | 5% | 19% | 0% |  |
| LTCUSDT | 4% | 5% | 20% | 0% |  |
| 1000PEPEUSDT | 4% | 5% | 19% | 0% |  |
| XLMUSDT | 4% | 7% | 18% | 0% |  |
| SOLUSDT | 4% | 6% | 19% | 0% |  |
| XRPUSDT | 4% | 5% | 18% | 0% |  |
