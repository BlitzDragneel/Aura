# Fast scouts (15-minute candles, 4-hour horizon) — forward record

Updated 2026-12-25 19:01 UTC. Predictions so far: 5021; scored (horizon passed): 4871. Current models trained to 2026-11-03; historical rows may use earlier models. Every prediction is written before its outcome is known. Information only: no bot trades these.


Prospective paper markouts: prospective_fastup_summary.json (separate hashed model cohorts; no real fills).
| Scout | forward AUC | flagged calls | hit rate when flagged | base rate | paper P&L of flags after costs |
|---|---|---|---|---|---|
| UpScout | 0.605 | 82 | 46.3% | 12.7% | +73 bp/trade |
| DownScout | 0.660 | 87 | 33.3% | 17.1% | -55 bp/trade |

Skill is real only if forward AUC stays above 0.55 and flagged hit rates stay above the base rate over hundreds of scored calls (history: UpScout AUC 0.61, DownScout 0.57 in 2025–26).

## Latest call (2026-12-25T18:45 UTC)

| coin | P(up move 4h) | P(down move 4h) | P(trend turns up) | P(trend turns down) | flags |
|---|---|---|---|---|---|
| TRXUSDT | 11% | 9% | 0% | 21% |  |
| LTCUSDT | 7% | 6% | 0% | 18% |  |
| APTUSDT | 6% | 6% | 22% | 0% |  |
| WIFUSDT | 6% | 6% | 22% | 0% |  |
| TIAUSDT | 6% | 6% | 21% | 0% |  |
| ATOMUSDT | 6% | 6% | 0% | 17% |  |
| XRPUSDT | 6% | 6% | 0% | 15% |  |
| DOGEUSDT | 6% | 5% | 22% | 0% |  |
| 1000PEPEUSDT | 6% | 5% | 25% | 0% |  |
| FILUSDT | 6% | 6% | 25% | 0% |  |
| OPUSDT | 6% | 6% | 20% | 0% |  |
| ARBUSDT | 6% | 5% | 20% | 0% |  |
| SEIUSDT | 6% | 6% | 23% | 0% |  |
| BNBUSDT | 6% | 6% | 0% | 11% |  |
| AAVEUSDT | 6% | 5% | 22% | 0% |  |
| NEARUSDT | 6% | 5% | 0% | 14% |  |
| DOTUSDT | 5% | 5% | 24% | 0% |  |
| SUIUSDT | 5% | 5% | 21% | 0% |  |
| INJUSDT | 5% | 5% | 0% | 13% |  |
| BTCUSDT | 5% | 5% | 0% | 12% |  |
| UNIUSDT | 5% | 5% | 20% | 0% |  |
| BCHUSDT | 5% | 6% | 22% | 0% |  |
| ETCUSDT | 5% | 6% | 22% | 0% |  |
| ETHUSDT | 5% | 5% | 0% | 12% |  |
| SOLUSDT | 5% | 6% | 0% | 12% |  |
| AVAXUSDT | 5% | 5% | 22% | 0% |  |
| LINKUSDT | 5% | 6% | 20% | 0% |  |
| XLMUSDT | 5% | 6% | 20% | 0% |  |
| ADAUSDT | 5% | 5% | 19% | 0% |  |
| HBARUSDT | 5% | 5% | 20% | 0% |  |
