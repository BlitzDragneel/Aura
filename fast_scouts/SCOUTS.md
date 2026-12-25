# Fast scouts (15-minute candles, 4-hour horizon) — forward record

Updated 2026-12-25 18:01 UTC. Predictions so far: 4991; scored (horizon passed): 4841. Current models trained to 2026-11-03; historical rows may use earlier models. Every prediction is written before its outcome is known. Information only: no bot trades these.


Prospective paper markouts: prospective_fastup_summary.json (separate hashed model cohorts; no real fills).
| Scout | forward AUC | flagged calls | hit rate when flagged | base rate | paper P&L of flags after costs |
|---|---|---|---|---|---|
| UpScout | 0.605 | 82 | 46.3% | 12.8% | +73 bp/trade |
| DownScout | 0.660 | 87 | 33.3% | 17.2% | -55 bp/trade |

Skill is real only if forward AUC stays above 0.55 and flagged hit rates stay above the base rate over hundreds of scored calls (history: UpScout AUC 0.61, DownScout 0.57 in 2025–26).

## Latest call (2026-12-25T17:45 UTC)

| coin | P(up move 4h) | P(down move 4h) | P(trend turns up) | P(trend turns down) | flags |
|---|---|---|---|---|---|
| TRXUSDT | 9% | 9% | 0% | 19% |  |
| DOGEUSDT | 9% | 9% | 27% | 0% |  |
| TIAUSDT | 8% | 7% | 22% | 0% |  |
| AAVEUSDT | 8% | 6% | 25% | 0% |  |
| LTCUSDT | 7% | 7% | 24% | 0% |  |
| BNBUSDT | 7% | 7% | 25% | 0% |  |
| FILUSDT | 7% | 6% | 22% | 0% |  |
| SUIUSDT | 7% | 6% | 26% | 0% |  |
| 1000PEPEUSDT | 7% | 6% | 23% | 0% |  |
| ATOMUSDT | 7% | 6% | 22% | 0% |  |
| DOTUSDT | 7% | 6% | 26% | 0% |  |
| ETCUSDT | 7% | 7% | 25% | 0% |  |
| BTCUSDT | 6% | 6% | 22% | 0% |  |
| ETHUSDT | 6% | 6% | 21% | 0% |  |
| SEIUSDT | 6% | 6% | 22% | 0% |  |
| AVAXUSDT | 6% | 6% | 23% | 0% |  |
| WIFUSDT | 6% | 6% | 22% | 0% |  |
| XRPUSDT | 6% | 6% | 22% | 0% |  |
| BCHUSDT | 6% | 6% | 21% | 0% |  |
| LINKUSDT | 6% | 6% | 25% | 0% |  |
| SOLUSDT | 6% | 6% | 22% | 0% |  |
| ARBUSDT | 6% | 5% | 22% | 0% |  |
| OPUSDT | 6% | 6% | 24% | 0% |  |
| UNIUSDT | 6% | 6% | 22% | 0% |  |
| NEARUSDT | 6% | 6% | 21% | 0% |  |
| XLMUSDT | 6% | 6% | 24% | 0% |  |
| INJUSDT | 6% | 6% | 23% | 0% |  |
| ADAUSDT | 6% | 6% | 23% | 0% |  |
| APTUSDT | 6% | 6% | 20% | 0% |  |
| HBARUSDT | 5% | 6% | 22% | 0% |  |
