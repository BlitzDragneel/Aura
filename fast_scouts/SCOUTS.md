# Fast scouts (15-minute candles, 4-hour horizon) — forward record

Updated 2026-12-23 10:46 UTC. Predictions so far: 3973; scored (horizon passed): 3944. Current models trained to 2026-11-03; historical rows may use earlier models. Every prediction is written before its outcome is known. Information only: no bot trades these.


Prospective paper markouts: prospective_fastup_summary.json (separate hashed model cohorts; no real fills).
| Scout | forward AUC | flagged calls | hit rate when flagged | base rate | paper P&L of flags after costs |
|---|---|---|---|---|---|
| UpScout | 0.659 | 80 | 47.5% | 12.6% | +80 bp/trade |
| DownScout | 0.612 | 87 | 33.3% | 17.6% | -55 bp/trade |

Skill is real only if forward AUC stays above 0.55 and flagged hit rates stay above the base rate over hundreds of scored calls (history: UpScout AUC 0.61, DownScout 0.57 in 2025–26).

## Latest call (2026-12-23T10:30 UTC)

| coin | P(up move 4h) | P(down move 4h) | P(trend turns up) | P(trend turns down) | flags |
|---|---|---|---|---|---|
| TRXUSDT | 16% | 16% | 27% | 0% |  |
| ARBUSDT | 15% | 19% | 0% | 37% |  |
| INJUSDT | 11% | 17% | 0% | 34% |  |
| XRPUSDT | 11% | 14% | 0% | 31% |  |
| HBARUSDT | 11% | 18% | 0% | 31% |  |
| LINKUSDT | 11% | 17% | 0% | 34% |  |
| ADAUSDT | 11% | 14% | 0% | 33% |  |
| SEIUSDT | 11% | 16% | 0% | 34% |  |
| XLMUSDT | 11% | 16% | 0% | 36% |  |
| DOTUSDT | 11% | 14% | 0% | 36% |  |
| ETCUSDT | 11% | 11% | 0% | 24% |  |
| SOLUSDT | 10% | 14% | 0% | 33% |  |
| LTCUSDT | 10% | 18% | 0% | 36% |  |
| AVAXUSDT | 10% | 14% | 0% | 27% |  |
| BNBUSDT | 10% | 14% | 0% | 28% |  |
| OPUSDT | 10% | 12% | 0% | 33% |  |
| ATOMUSDT | 10% | 12% | 0% | 28% |  |
| AAVEUSDT | 10% | 16% | 0% | 34% |  |
| DOGEUSDT | 10% | 11% | 0% | 29% |  |
| WIFUSDT | 10% | 16% | 0% | 35% |  |
| APTUSDT | 10% | 16% | 0% | 34% |  |
| SUIUSDT | 10% | 15% | 0% | 35% |  |
| BCHUSDT | 10% | 13% | 0% | 32% |  |
| UNIUSDT | 10% | 12% | 0% | 37% |  |
| TIAUSDT | 10% | 14% | 0% | 34% |  |
| BTCUSDT | 10% | 10% | 19% | 0% |  |
| ETHUSDT | 9% | 10% | 17% | 0% |  |
| FILUSDT | 9% | 10% | 0% | 33% |  |
| NEARUSDT | 9% | 14% | 0% | 33% |  |
