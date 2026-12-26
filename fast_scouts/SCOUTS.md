# Fast scouts (15-minute candles, 4-hour horizon) — forward record

Updated 2026-12-26 17:01 UTC. Predictions so far: 5771; scored (horizon passed): 5651. Current models trained to 2026-11-03; historical rows may use earlier models. Every prediction is written before its outcome is known. Information only: no bot trades these.


Prospective paper markouts: prospective_fastup_summary.json (separate hashed model cohorts; no real fills).
| Scout | forward AUC | flagged calls | hit rate when flagged | base rate | paper P&L of flags after costs |
|---|---|---|---|---|---|
| UpScout | 0.625 | 82 | 46.3% | 11.4% | +73 bp/trade |
| DownScout | 0.655 | 87 | 33.3% | 16.7% | -55 bp/trade |

Skill is real only if forward AUC stays above 0.55 and flagged hit rates stay above the base rate over hundreds of scored calls (history: UpScout AUC 0.61, DownScout 0.57 in 2025–26).

## Latest call (2026-12-26T16:45 UTC)

| coin | P(up move 4h) | P(down move 4h) | P(trend turns up) | P(trend turns down) | flags |
|---|---|---|---|---|---|
| HBARUSDT | 11% | 8% | 0% | 24% |  |
| XLMUSDT | 10% | 8% | 27% | 0% |  |
| SEIUSDT | 10% | 9% | 26% | 0% |  |
| UNIUSDT | 9% | 6% | 0% | 18% |  |
| TRXUSDT | 9% | 6% | 0% | 19% |  |
| ADAUSDT | 9% | 7% | 0% | 16% |  |
| AVAXUSDT | 8% | 8% | 26% | 0% |  |
| WIFUSDT | 8% | 7% | 22% | 0% |  |
| LTCUSDT | 8% | 6% | 25% | 0% |  |
| NEARUSDT | 7% | 5% | 20% | 0% |  |
| DOTUSDT | 7% | 7% | 0% | 17% |  |
| OPUSDT | 7% | 6% | 23% | 0% |  |
| XRPUSDT | 7% | 6% | 21% | 0% |  |
| SUIUSDT | 7% | 7% | 24% | 0% |  |
| ETCUSDT | 7% | 7% | 0% | 16% |  |
| ETHUSDT | 7% | 5% | 16% | 0% |  |
| AAVEUSDT | 6% | 5% | 0% | 17% |  |
| TIAUSDT | 6% | 5% | 22% | 0% |  |
| BNBUSDT | 6% | 5% | 18% | 0% |  |
| BTCUSDT | 6% | 5% | 0% | 17% |  |
| APTUSDT | 6% | 7% | 22% | 0% |  |
| SOLUSDT | 6% | 6% | 19% | 0% |  |
| BCHUSDT | 6% | 5% | 0% | 18% |  |
| ARBUSDT | 6% | 6% | 20% | 0% |  |
| INJUSDT | 6% | 5% | 0% | 17% |  |
| LINKUSDT | 6% | 6% | 21% | 0% |  |
| ATOMUSDT | 6% | 7% | 21% | 0% |  |
| DOGEUSDT | 6% | 6% | 0% | 16% |  |
| FILUSDT | 5% | 6% | 23% | 0% |  |
| 1000PEPEUSDT | 5% | 5% | 0% | 17% |  |
