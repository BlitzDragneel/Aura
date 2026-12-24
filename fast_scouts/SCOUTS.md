# Fast scouts (15-minute candles, 4-hour horizon) — forward record

Updated 2026-12-24 09:30 UTC. Predictions so far: 4091; scored (horizon passed): 4061. Current models trained to 2026-11-03; historical rows may use earlier models. Every prediction is written before its outcome is known. Information only: no bot trades these.


Prospective paper markouts: prospective_fastup_summary.json (separate hashed model cohorts; no real fills).
| Scout | forward AUC | flagged calls | hit rate when flagged | base rate | paper P&L of flags after costs |
|---|---|---|---|---|---|
| UpScout | 0.656 | 80 | 47.5% | 12.5% | +80 bp/trade |
| DownScout | 0.618 | 87 | 33.3% | 17.4% | -55 bp/trade |

Skill is real only if forward AUC stays above 0.55 and flagged hit rates stay above the base rate over hundreds of scored calls (history: UpScout AUC 0.61, DownScout 0.57 in 2025–26).

## Latest call (2026-12-24T09:15 UTC)

| coin | P(up move 4h) | P(down move 4h) | P(trend turns up) | P(trend turns down) | flags |
|---|---|---|---|---|---|
| ETHUSDT | 14% | 11% | 0% | 29% |  |
| INJUSDT | 13% | 12% | 0% | 30% |  |
| ARBUSDT | 13% | 11% | 0% | 26% |  |
| HBARUSDT | 12% | 11% | 0% | 27% |  |
| UNIUSDT | 12% | 9% | 0% | 28% |  |
| TRXUSDT | 12% | 9% | 0% | 23% |  |
| BNBUSDT | 12% | 10% | 0% | 26% |  |
| XRPUSDT | 11% | 10% | 0% | 27% |  |
| XLMUSDT | 11% | 12% | 0% | 30% |  |
| ADAUSDT | 11% | 11% | 0% | 29% |  |
| BTCUSDT | 11% | 12% | 0% | 27% |  |
| APTUSDT | 11% | 9% | 0% | 24% |  |
| AVAXUSDT | 11% | 9% | 0% | 23% |  |
| OPUSDT | 10% | 11% | 0% | 31% |  |
| SOLUSDT | 10% | 11% | 0% | 29% |  |
| SUIUSDT | 10% | 9% | 0% | 26% |  |
| DOTUSDT | 10% | 10% | 0% | 24% |  |
| ETCUSDT | 10% | 9% | 0% | 25% |  |
| AAVEUSDT | 10% | 10% | 0% | 26% |  |
| BCHUSDT | 10% | 10% | 0% | 24% |  |
| LINKUSDT | 10% | 10% | 0% | 25% |  |
| TIAUSDT | 9% | 9% | 0% | 25% |  |
| DOGEUSDT | 9% | 9% | 0% | 23% |  |
| WIFUSDT | 9% | 9% | 0% | 25% |  |
| SEIUSDT | 9% | 11% | 0% | 25% |  |
| 1000PEPEUSDT | 8% | 11% | 0% | 27% |  |
| FILUSDT | 8% | 9% | 0% | 21% |  |
| ATOMUSDT | 8% | 10% | 0% | 25% |  |
| LTCUSDT | 8% | 11% | 0% | 24% |  |
| NEARUSDT | 8% | 9% | 0% | 24% |  |
