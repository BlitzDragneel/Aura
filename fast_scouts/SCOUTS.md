# Fast scouts (15-minute candles, 4-hour horizon) — forward record

Updated 2026-12-25 23:01 UTC. Predictions so far: 5171; scored (horizon passed): 5021. Current models trained to 2026-11-03; historical rows may use earlier models. Every prediction is written before its outcome is known. Information only: no bot trades these.


Prospective paper markouts: prospective_fastup_summary.json (separate hashed model cohorts; no real fills).
| Scout | forward AUC | flagged calls | hit rate when flagged | base rate | paper P&L of flags after costs |
|---|---|---|---|---|---|
| UpScout | 0.613 | 82 | 46.3% | 12.4% | +73 bp/trade |
| DownScout | 0.667 | 87 | 33.3% | 16.7% | -55 bp/trade |

Skill is real only if forward AUC stays above 0.55 and flagged hit rates stay above the base rate over hundreds of scored calls (history: UpScout AUC 0.61, DownScout 0.57 in 2025–26).

## Latest call (2026-12-25T22:45 UTC)

| coin | P(up move 4h) | P(down move 4h) | P(trend turns up) | P(trend turns down) | flags |
|---|---|---|---|---|---|
| FILUSDT | 12% | 9% | 23% | 0% |  |
| ETCUSDT | 11% | 10% | 0% | 22% |  |
| BTCUSDT | 10% | 9% | 0% | 27% |  |
| BNBUSDT | 10% | 9% | 0% | 22% |  |
| ETHUSDT | 10% | 9% | 0% | 24% |  |
| AVAXUSDT | 10% | 9% | 0% | 21% |  |
| AAVEUSDT | 10% | 9% | 0% | 23% |  |
| LTCUSDT | 10% | 9% | 0% | 20% |  |
| BCHUSDT | 10% | 9% | 0% | 23% |  |
| TRXUSDT | 10% | 9% | 27% | 0% |  |
| WIFUSDT | 10% | 8% | 0% | 21% |  |
| LINKUSDT | 10% | 9% | 0% | 23% |  |
| 1000PEPEUSDT | 10% | 9% | 0% | 21% |  |
| SEIUSDT | 9% | 9% | 0% | 22% |  |
| SOLUSDT | 9% | 9% | 0% | 23% |  |
| TIAUSDT | 9% | 8% | 0% | 23% |  |
| ADAUSDT | 9% | 9% | 0% | 21% |  |
| DOTUSDT | 9% | 9% | 0% | 23% |  |
| DOGEUSDT | 9% | 9% | 0% | 22% |  |
| SUIUSDT | 9% | 9% | 0% | 22% |  |
| XRPUSDT | 9% | 9% | 0% | 23% |  |
| NEARUSDT | 9% | 8% | 0% | 24% |  |
| OPUSDT | 9% | 9% | 0% | 22% |  |
| ATOMUSDT | 8% | 9% | 25% | 0% |  |
| APTUSDT | 8% | 9% | 0% | 21% |  |
| INJUSDT | 8% | 8% | 0% | 22% |  |
| HBARUSDT | 8% | 9% | 0% | 21% |  |
| XLMUSDT | 8% | 10% | 0% | 21% |  |
| UNIUSDT | 8% | 9% | 0% | 23% |  |
| ARBUSDT | 8% | 7% | 0% | 20% |  |
