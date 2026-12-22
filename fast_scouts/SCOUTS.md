# Fast scouts (15-minute candles, 4-hour horizon) — forward record

Updated 2026-12-22 18:11 UTC. Predictions so far: 3886; scored (horizon passed): 3857. Current models trained to 2026-11-03; historical rows may use earlier models. Every prediction is written before its outcome is known. Information only: no bot trades these.


Prospective paper markouts: prospective_fastup_summary.json (separate hashed model cohorts; no real fills).
| Scout | forward AUC | flagged calls | hit rate when flagged | base rate | paper P&L of flags after costs |
|---|---|---|---|---|---|
| UpScout | 0.659 | 62 | 61.3% | 12.2% | +197 bp/trade |
| DownScout | 0.623 | 87 | 33.3% | 17.3% | -55 bp/trade |

Skill is real only if forward AUC stays above 0.55 and flagged hit rates stay above the base rate over hundreds of scored calls (history: UpScout AUC 0.61, DownScout 0.57 in 2025–26).

## Latest call (2026-12-22T17:45 UTC)

| coin | P(up move 4h) | P(down move 4h) | P(trend turns up) | P(trend turns down) | flags |
|---|---|---|---|---|---|
| NEARUSDT | 20% | 13% | 38% | 0% | TURN↑ |
| WIFUSDT | 17% | 12% | 33% | 0% |  |
| SUIUSDT | 16% | 12% | 35% | 0% |  |
| HBARUSDT | 16% | 13% | 34% | 0% |  |
| ATOMUSDT | 16% | 14% | 0% | 25% |  |
| LTCUSDT | 16% | 13% | 32% | 0% |  |
| APTUSDT | 16% | 12% | 34% | 0% |  |
| ARBUSDT | 15% | 13% | 34% | 0% |  |
| AVAXUSDT | 15% | 12% | 33% | 0% |  |
| TIAUSDT | 15% | 12% | 32% | 0% |  |
| ADAUSDT | 15% | 12% | 33% | 0% |  |
| SEIUSDT | 14% | 13% | 27% | 0% |  |
| AAVEUSDT | 14% | 12% | 32% | 0% |  |
| UNIUSDT | 14% | 13% | 32% | 0% |  |
| BNBUSDT | 14% | 12% | 29% | 0% |  |
| DOTUSDT | 13% | 12% | 29% | 0% |  |
| XRPUSDT | 13% | 12% | 30% | 0% |  |
| OPUSDT | 13% | 9% | 0% | 23% |  |
| LINKUSDT | 13% | 12% | 30% | 0% |  |
| BTCUSDT | 13% | 11% | 29% | 0% |  |
| SOLUSDT | 13% | 12% | 31% | 0% |  |
| ETCUSDT | 13% | 12% | 29% | 0% |  |
| XLMUSDT | 12% | 12% | 32% | 0% |  |
| ETHUSDT | 12% | 12% | 29% | 0% |  |
| FILUSDT | 12% | 14% | 0% | 27% |  |
| DOGEUSDT | 12% | 12% | 28% | 0% |  |
| TRXUSDT | 11% | 10% | 28% | 0% |  |
| INJUSDT | 11% | 11% | 28% | 0% |  |
| BCHUSDT | 11% | 12% | 27% | 0% |  |
