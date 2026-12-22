# Fast scouts (15-minute candles, 4-hour horizon) — forward record

Updated 2026-12-22 03:48 UTC. Predictions so far: 3828; scored (horizon passed): 3799. Current models trained to 2026-11-03; historical rows may use earlier models. Every prediction is written before its outcome is known. Information only: no bot trades these.


Prospective paper markouts: prospective_fastup_summary.json (separate hashed model cohorts; no real fills).
| Scout | forward AUC | flagged calls | hit rate when flagged | base rate | paper P&L of flags after costs |
|---|---|---|---|---|---|
| UpScout | 0.662 | 62 | 61.3% | 12.3% | +197 bp/trade |
| DownScout | 0.627 | 87 | 33.3% | 16.5% | -55 bp/trade |

Skill is real only if forward AUC stays above 0.55 and flagged hit rates stay above the base rate over hundreds of scored calls (history: UpScout AUC 0.61, DownScout 0.57 in 2025–26).

## Latest call (2026-12-22T03:30 UTC)

| coin | P(up move 4h) | P(down move 4h) | P(trend turns up) | P(trend turns down) | flags |
|---|---|---|---|---|---|
| WIFUSDT | 15% | 11% | 32% | 0% |  |
| TIAUSDT | 14% | 10% | 0% | 20% |  |
| BCHUSDT | 14% | 17% | 0% | 33% |  |
| NEARUSDT | 13% | 9% | 30% | 0% |  |
| ATOMUSDT | 13% | 10% | 0% | 26% |  |
| SUIUSDT | 12% | 10% | 0% | 21% |  |
| INJUSDT | 12% | 16% | 0% | 31% |  |
| DOTUSDT | 12% | 10% | 29% | 0% |  |
| HBARUSDT | 11% | 9% | 28% | 0% |  |
| TRXUSDT | 11% | 10% | 0% | 22% |  |
| APTUSDT | 11% | 11% | 29% | 0% |  |
| XLMUSDT | 10% | 8% | 0% | 22% |  |
| BTCUSDT | 10% | 10% | 0% | 27% |  |
| AVAXUSDT | 9% | 9% | 0% | 22% |  |
| ADAUSDT | 9% | 10% | 0% | 24% |  |
| XRPUSDT | 9% | 9% | 0% | 22% |  |
| ARBUSDT | 9% | 8% | 0% | 18% |  |
| ETHUSDT | 9% | 9% | 0% | 24% |  |
| SOLUSDT | 9% | 10% | 0% | 22% |  |
| ETCUSDT | 9% | 9% | 0% | 24% |  |
| UNIUSDT | 9% | 11% | 0% | 28% |  |
| LTCUSDT | 9% | 9% | 0% | 23% |  |
| BNBUSDT | 9% | 9% | 0% | 24% |  |
| DOGEUSDT | 9% | 10% | 0% | 24% |  |
| SEIUSDT | 8% | 9% | 0% | 22% |  |
| AAVEUSDT | 8% | 9% | 0% | 24% |  |
| FILUSDT | 8% | 8% | 25% | 0% |  |
| OPUSDT | 8% | 9% | 0% | 22% |  |
| LINKUSDT | 8% | 8% | 0% | 23% |  |
