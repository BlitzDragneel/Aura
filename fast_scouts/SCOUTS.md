# Fast scouts (15-minute candles, 4-hour horizon) — forward record

Updated 2026-12-24 02:46 UTC. Predictions so far: 4061; scored (horizon passed): 4031. Current models trained to 2026-11-03; historical rows may use earlier models. Every prediction is written before its outcome is known. Information only: no bot trades these.


Prospective paper markouts: prospective_fastup_summary.json (separate hashed model cohorts; no real fills).
| Scout | forward AUC | flagged calls | hit rate when flagged | base rate | paper P&L of flags after costs |
|---|---|---|---|---|---|
| UpScout | 0.656 | 80 | 47.5% | 12.5% | +80 bp/trade |
| DownScout | 0.615 | 87 | 33.3% | 17.5% | -55 bp/trade |

Skill is real only if forward AUC stays above 0.55 and flagged hit rates stay above the base rate over hundreds of scored calls (history: UpScout AUC 0.61, DownScout 0.57 in 2025–26).

## Latest call (2026-12-24T02:30 UTC)

| coin | P(up move 4h) | P(down move 4h) | P(trend turns up) | P(trend turns down) | flags |
|---|---|---|---|---|---|
| TRXUSDT | 11% | 12% | 0% | 30% |  |
| UNIUSDT | 11% | 8% | 0% | 24% |  |
| AVAXUSDT | 10% | 9% | 0% | 25% |  |
| AAVEUSDT | 10% | 8% | 0% | 25% |  |
| ETHUSDT | 9% | 8% | 0% | 24% |  |
| WIFUSDT | 9% | 6% | 19% | 0% |  |
| SEIUSDT | 9% | 8% | 0% | 26% |  |
| XLMUSDT | 9% | 7% | 19% | 0% |  |
| HBARUSDT | 9% | 8% | 0% | 24% |  |
| XRPUSDT | 9% | 6% | 0% | 21% |  |
| BNBUSDT | 9% | 7% | 19% | 0% |  |
| BTCUSDT | 8% | 7% | 0% | 23% |  |
| LINKUSDT | 8% | 7% | 0% | 23% |  |
| LTCUSDT | 8% | 7% | 0% | 24% |  |
| DOGEUSDT | 8% | 6% | 0% | 22% |  |
| SOLUSDT | 8% | 6% | 0% | 22% |  |
| DOTUSDT | 8% | 5% | 16% | 0% |  |
| ADAUSDT | 8% | 6% | 0% | 22% |  |
| BCHUSDT | 8% | 6% | 0% | 22% |  |
| ETCUSDT | 7% | 6% | 0% | 21% |  |
| OPUSDT | 7% | 6% | 17% | 0% |  |
| SUIUSDT | 7% | 5% | 17% | 0% |  |
| ATOMUSDT | 7% | 8% | 19% | 0% |  |
| 1000PEPEUSDT | 6% | 5% | 0% | 18% |  |
| TIAUSDT | 6% | 4% | 17% | 0% |  |
| ARBUSDT | 6% | 5% | 16% | 0% |  |
| APTUSDT | 6% | 6% | 17% | 0% |  |
| INJUSDT | 6% | 4% | 16% | 0% |  |
| NEARUSDT | 6% | 4% | 17% | 0% |  |
| FILUSDT | 6% | 5% | 17% | 0% |  |
