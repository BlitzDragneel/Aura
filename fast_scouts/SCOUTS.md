# Fast scouts (15-minute candles, 4-hour horizon) — forward record

Updated 2026-12-27 01:01 UTC. Predictions so far: 6071; scored (horizon passed): 5921. Current models trained to 2026-11-03; historical rows may use earlier models. Every prediction is written before its outcome is known. Information only: no bot trades these.


Prospective paper markouts: prospective_fastup_summary.json (separate hashed model cohorts; no real fills).
| Scout | forward AUC | flagged calls | hit rate when flagged | base rate | paper P&L of flags after costs |
|---|---|---|---|---|---|
| UpScout | 0.634 | 82 | 46.3% | 11.0% | +73 bp/trade |
| DownScout | 0.667 | 87 | 33.3% | 16.0% | -55 bp/trade |

Skill is real only if forward AUC stays above 0.55 and flagged hit rates stay above the base rate over hundreds of scored calls (history: UpScout AUC 0.61, DownScout 0.57 in 2025–26).

## Latest call (2026-12-27T00:45 UTC)

| coin | P(up move 4h) | P(down move 4h) | P(trend turns up) | P(trend turns down) | flags |
|---|---|---|---|---|---|
| TRXUSDT | 16% | 10% | 0% | 22% |  |
| SUIUSDT | 13% | 9% | 35% | 0% |  |
| UNIUSDT | 12% | 10% | 0% | 26% |  |
| SEIUSDT | 12% | 9% | 0% | 25% |  |
| HBARUSDT | 11% | 9% | 34% | 0% |  |
| AVAXUSDT | 11% | 7% | 0% | 21% |  |
| SOLUSDT | 10% | 8% | 30% | 0% |  |
| NEARUSDT | 10% | 8% | 0% | 23% |  |
| ATOMUSDT | 10% | 10% | 0% | 24% |  |
| ETCUSDT | 10% | 8% | 31% | 0% |  |
| OPUSDT | 10% | 7% | 0% | 22% |  |
| FILUSDT | 10% | 7% | 0% | 21% |  |
| WIFUSDT | 10% | 6% | 0% | 24% |  |
| ARBUSDT | 10% | 7% | 0% | 23% |  |
| ADAUSDT | 9% | 7% | 33% | 0% |  |
| INJUSDT | 9% | 7% | 31% | 23% |  |
| BNBUSDT | 9% | 7% | 0% | 20% |  |
| APTUSDT | 9% | 7% | 31% | 0% |  |
| DOTUSDT | 9% | 6% | 0% | 21% |  |
| XRPUSDT | 9% | 7% | 27% | 0% |  |
| LINKUSDT | 9% | 6% | 26% | 0% |  |
| XLMUSDT | 9% | 7% | 28% | 0% |  |
| AAVEUSDT | 9% | 6% | 0% | 20% |  |
| LTCUSDT | 9% | 7% | 0% | 19% |  |
| BTCUSDT | 8% | 7% | 0% | 19% |  |
| ETHUSDT | 8% | 6% | 0% | 19% |  |
| TIAUSDT | 8% | 6% | 25% | 0% |  |
| DOGEUSDT | 8% | 7% | 31% | 0% |  |
| 1000PEPEUSDT | 8% | 6% | 26% | 0% |  |
| BCHUSDT | 8% | 6% | 25% | 0% |  |
