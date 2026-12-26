# Fast scouts (15-minute candles, 4-hour horizon) — forward record

Updated 2026-12-26 21:01 UTC. Predictions so far: 5921; scored (horizon passed): 5771. Current models trained to 2026-11-03; historical rows may use earlier models. Every prediction is written before its outcome is known. Information only: no bot trades these.


Prospective paper markouts: prospective_fastup_summary.json (separate hashed model cohorts; no real fills).
| Scout | forward AUC | flagged calls | hit rate when flagged | base rate | paper P&L of flags after costs |
|---|---|---|---|---|---|
| UpScout | 0.627 | 82 | 46.3% | 11.2% | +73 bp/trade |
| DownScout | 0.661 | 87 | 33.3% | 16.3% | -55 bp/trade |

Skill is real only if forward AUC stays above 0.55 and flagged hit rates stay above the base rate over hundreds of scored calls (history: UpScout AUC 0.61, DownScout 0.57 in 2025–26).

## Latest call (2026-12-26T20:45 UTC)

| coin | P(up move 4h) | P(down move 4h) | P(trend turns up) | P(trend turns down) | flags |
|---|---|---|---|---|---|
| UNIUSDT | 12% | 7% | 0% | 23% |  |
| TRXUSDT | 11% | 7% | 0% | 20% |  |
| NEARUSDT | 10% | 7% | 0% | 23% |  |
| ATOMUSDT | 10% | 10% | 27% | 0% |  |
| ADAUSDT | 10% | 7% | 0% | 22% |  |
| APTUSDT | 9% | 7% | 0% | 22% |  |
| HBARUSDT | 8% | 7% | 0% | 23% |  |
| SUIUSDT | 8% | 7% | 0% | 22% |  |
| OPUSDT | 8% | 7% | 22% | 0% |  |
| WIFUSDT | 8% | 7% | 0% | 21% |  |
| AVAXUSDT | 8% | 8% | 0% | 18% |  |
| ETCUSDT | 8% | 7% | 0% | 21% |  |
| INJUSDT | 8% | 7% | 0% | 21% |  |
| LINKUSDT | 8% | 6% | 0% | 20% |  |
| FILUSDT | 7% | 6% | 0% | 23% |  |
| LTCUSDT | 7% | 7% | 0% | 22% |  |
| XRPUSDT | 7% | 7% | 0% | 21% |  |
| SEIUSDT | 7% | 7% | 0% | 21% |  |
| ETHUSDT | 7% | 7% | 0% | 22% |  |
| SOLUSDT | 7% | 7% | 0% | 22% |  |
| XLMUSDT | 7% | 8% | 0% | 25% |  |
| BTCUSDT | 7% | 7% | 0% | 20% |  |
| BNBUSDT | 7% | 7% | 0% | 21% |  |
| TIAUSDT | 7% | 6% | 0% | 24% |  |
| DOTUSDT | 7% | 8% | 0% | 25% |  |
| BCHUSDT | 6% | 6% | 0% | 19% |  |
| AAVEUSDT | 6% | 6% | 19% | 0% |  |
| ARBUSDT | 6% | 6% | 19% | 0% |  |
| DOGEUSDT | 6% | 7% | 20% | 0% |  |
| 1000PEPEUSDT | 6% | 6% | 18% | 0% |  |
