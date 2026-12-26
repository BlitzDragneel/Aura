# Fast scouts (15-minute candles, 4-hour horizon) — forward record

Updated 2026-12-26 04:01 UTC. Predictions so far: 5351; scored (horizon passed): 5201. Current models trained to 2026-11-03; historical rows may use earlier models. Every prediction is written before its outcome is known. Information only: no bot trades these.


Prospective paper markouts: prospective_fastup_summary.json (separate hashed model cohorts; no real fills).
| Scout | forward AUC | flagged calls | hit rate when flagged | base rate | paper P&L of flags after costs |
|---|---|---|---|---|---|
| UpScout | 0.609 | 82 | 46.3% | 12.4% | +73 bp/trade |
| DownScout | 0.668 | 87 | 33.3% | 16.5% | -55 bp/trade |

Skill is real only if forward AUC stays above 0.55 and flagged hit rates stay above the base rate over hundreds of scored calls (history: UpScout AUC 0.61, DownScout 0.57 in 2025–26).

## Latest call (2026-12-26T03:45 UTC)

| coin | P(up move 4h) | P(down move 4h) | P(trend turns up) | P(trend turns down) | flags |
|---|---|---|---|---|---|
| DOTUSDT | 12% | 11% | 29% | 0% |  |
| FILUSDT | 12% | 12% | 29% | 0% |  |
| TIAUSDT | 11% | 11% | 27% | 0% |  |
| AVAXUSDT | 11% | 13% | 30% | 0% |  |
| LINKUSDT | 11% | 12% | 27% | 0% |  |
| ETCUSDT | 11% | 11% | 29% | 0% |  |
| NEARUSDT | 11% | 9% | 0% | 19% |  |
| OPUSDT | 11% | 11% | 28% | 0% |  |
| DOGEUSDT | 11% | 11% | 30% | 0% |  |
| UNIUSDT | 10% | 10% | 29% | 0% |  |
| HBARUSDT | 10% | 9% | 28% | 0% |  |
| XLMUSDT | 10% | 12% | 29% | 0% |  |
| INJUSDT | 10% | 10% | 26% | 0% |  |
| WIFUSDT | 10% | 9% | 29% | 0% |  |
| SUIUSDT | 10% | 9% | 28% | 0% |  |
| ARBUSDT | 10% | 8% | 28% | 0% |  |
| SOLUSDT | 10% | 11% | 29% | 0% |  |
| ADAUSDT | 9% | 10% | 28% | 0% |  |
| BTCUSDT | 9% | 11% | 28% | 0% |  |
| ETHUSDT | 9% | 9% | 27% | 0% |  |
| LTCUSDT | 9% | 9% | 28% | 0% |  |
| APTUSDT | 9% | 8% | 27% | 0% |  |
| 1000PEPEUSDT | 9% | 9% | 27% | 0% |  |
| TRXUSDT | 9% | 7% | 27% | 0% |  |
| BCHUSDT | 9% | 10% | 29% | 0% |  |
| BNBUSDT | 8% | 10% | 29% | 0% |  |
| SEIUSDT | 8% | 7% | 28% | 0% |  |
| ATOMUSDT | 8% | 7% | 24% | 0% |  |
| XRPUSDT | 8% | 8% | 26% | 0% |  |
| AAVEUSDT | 7% | 6% | 27% | 0% |  |
