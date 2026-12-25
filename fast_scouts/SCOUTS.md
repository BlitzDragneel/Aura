# Fast scouts (15-minute candles, 4-hour horizon) — forward record

Updated 2026-12-25 05:01 UTC. Predictions so far: 4541; scored (horizon passed): 4391. Current models trained to 2026-11-03; historical rows may use earlier models. Every prediction is written before its outcome is known. Information only: no bot trades these.


Prospective paper markouts: prospective_fastup_summary.json (separate hashed model cohorts; no real fills).
| Scout | forward AUC | flagged calls | hit rate when flagged | base rate | paper P&L of flags after costs |
|---|---|---|---|---|---|
| UpScout | 0.636 | 82 | 46.3% | 13.0% | +73 bp/trade |
| DownScout | 0.624 | 87 | 33.3% | 16.9% | -55 bp/trade |

Skill is real only if forward AUC stays above 0.55 and flagged hit rates stay above the base rate over hundreds of scored calls (history: UpScout AUC 0.61, DownScout 0.57 in 2025–26).

## Latest call (2026-12-25T04:45 UTC)

| coin | P(up move 4h) | P(down move 4h) | P(trend turns up) | P(trend turns down) | flags |
|---|---|---|---|---|---|
| XLMUSDT | 10% | 10% | 0% | 25% |  |
| UNIUSDT | 10% | 10% | 0% | 27% |  |
| XRPUSDT | 10% | 8% | 23% | 0% |  |
| ATOMUSDT | 9% | 10% | 22% | 0% |  |
| BNBUSDT | 9% | 10% | 0% | 25% |  |
| HBARUSDT | 9% | 9% | 0% | 20% |  |
| ADAUSDT | 8% | 8% | 0% | 24% |  |
| SEIUSDT | 8% | 11% | 0% | 24% |  |
| SUIUSDT | 8% | 8% | 0% | 20% |  |
| SOLUSDT | 8% | 7% | 0% | 21% |  |
| BTCUSDT | 8% | 9% | 23% | 0% |  |
| WIFUSDT | 8% | 7% | 0% | 18% |  |
| DOGEUSDT | 8% | 9% | 21% | 0% |  |
| NEARUSDT | 8% | 7% | 20% | 0% |  |
| LTCUSDT | 8% | 8% | 21% | 0% |  |
| AVAXUSDT | 8% | 7% | 0% | 20% |  |
| ETHUSDT | 8% | 9% | 0% | 22% |  |
| AAVEUSDT | 8% | 7% | 21% | 0% |  |
| TRXUSDT | 8% | 4% | 0% | 15% |  |
| OPUSDT | 8% | 11% | 0% | 27% |  |
| BCHUSDT | 8% | 8% | 20% | 0% |  |
| 1000PEPEUSDT | 8% | 8% | 21% | 0% |  |
| LINKUSDT | 8% | 7% | 20% | 0% |  |
| APTUSDT | 8% | 9% | 21% | 0% |  |
| ETCUSDT | 8% | 8% | 0% | 22% |  |
| TIAUSDT | 7% | 9% | 20% | 0% |  |
| FILUSDT | 7% | 8% | 20% | 0% |  |
| DOTUSDT | 7% | 8% | 0% | 22% |  |
| INJUSDT | 6% | 7% | 19% | 0% |  |
| ARBUSDT | 6% | 6% | 0% | 21% |  |
