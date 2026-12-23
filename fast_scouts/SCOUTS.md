# Fast scouts (15-minute candles, 4-hour horizon) — forward record

Updated 2026-12-23 03:23 UTC. Predictions so far: 3944; scored (horizon passed): 3915. Current models trained to 2026-11-03; historical rows may use earlier models. Every prediction is written before its outcome is known. Information only: no bot trades these.


Prospective paper markouts: prospective_fastup_summary.json (separate hashed model cohorts; no real fills).
| Scout | forward AUC | flagged calls | hit rate when flagged | base rate | paper P&L of flags after costs |
|---|---|---|---|---|---|
| UpScout | 0.659 | 80 | 47.5% | 12.7% | +80 bp/trade |
| DownScout | 0.611 | 87 | 33.3% | 17.8% | -55 bp/trade |

Skill is real only if forward AUC stays above 0.55 and flagged hit rates stay above the base rate over hundreds of scored calls (history: UpScout AUC 0.61, DownScout 0.57 in 2025–26).

## Latest call (2026-12-23T03:00 UTC)

| coin | P(up move 4h) | P(down move 4h) | P(trend turns up) | P(trend turns down) | flags |
|---|---|---|---|---|---|
| TRXUSDT | 19% | 12% | 0% | 29% |  |
| ADAUSDT | 13% | 11% | 28% | 0% |  |
| ATOMUSDT | 13% | 10% | 29% | 0% |  |
| BTCUSDT | 13% | 10% | 27% | 0% |  |
| AAVEUSDT | 13% | 10% | 30% | 0% |  |
| AVAXUSDT | 13% | 10% | 28% | 0% |  |
| DOGEUSDT | 13% | 9% | 27% | 0% |  |
| BNBUSDT | 13% | 10% | 28% | 0% |  |
| NEARUSDT | 12% | 10% | 28% | 0% |  |
| UNIUSDT | 12% | 10% | 28% | 0% |  |
| SUIUSDT | 12% | 9% | 27% | 0% |  |
| SOLUSDT | 12% | 10% | 27% | 0% |  |
| ARBUSDT | 12% | 10% | 27% | 0% |  |
| XRPUSDT | 12% | 9% | 27% | 0% |  |
| FILUSDT | 12% | 9% | 27% | 0% |  |
| XLMUSDT | 12% | 9% | 25% | 0% |  |
| SEIUSDT | 12% | 8% | 27% | 0% |  |
| APTUSDT | 12% | 9% | 27% | 0% |  |
| TIAUSDT | 12% | 9% | 26% | 0% |  |
| DOTUSDT | 11% | 10% | 28% | 0% |  |
| ETHUSDT | 11% | 8% | 26% | 0% |  |
| LTCUSDT | 11% | 9% | 25% | 0% |  |
| BCHUSDT | 11% | 9% | 25% | 0% |  |
| HBARUSDT | 11% | 9% | 26% | 0% |  |
| LINKUSDT | 11% | 9% | 25% | 0% |  |
| ETCUSDT | 11% | 9% | 25% | 0% |  |
| OPUSDT | 11% | 8% | 25% | 0% |  |
| WIFUSDT | 10% | 9% | 27% | 0% |  |
| INJUSDT | 10% | 9% | 25% | 0% |  |
