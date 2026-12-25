# Fast scouts (15-minute candles, 4-hour horizon) — forward record

Updated 2026-12-25 13:01 UTC. Predictions so far: 4811; scored (horizon passed): 4661. Current models trained to 2026-11-03; historical rows may use earlier models. Every prediction is written before its outcome is known. Information only: no bot trades these.


Prospective paper markouts: prospective_fastup_summary.json (separate hashed model cohorts; no real fills).
| Scout | forward AUC | flagged calls | hit rate when flagged | base rate | paper P&L of flags after costs |
|---|---|---|---|---|---|
| UpScout | 0.616 | 82 | 46.3% | 13.3% | +73 bp/trade |
| DownScout | 0.642 | 87 | 33.3% | 15.9% | -55 bp/trade |

Skill is real only if forward AUC stays above 0.55 and flagged hit rates stay above the base rate over hundreds of scored calls (history: UpScout AUC 0.61, DownScout 0.57 in 2025–26).

## Latest call (2026-12-25T12:45 UTC)

| coin | P(up move 4h) | P(down move 4h) | P(trend turns up) | P(trend turns down) | flags |
|---|---|---|---|---|---|
| ETHUSDT | 17% | 15% | 0% | 31% |  |
| XRPUSDT | 17% | 19% | 0% | 32% |  |
| BTCUSDT | 17% | 18% | 0% | 30% |  |
| BNBUSDT | 17% | 18% | 0% | 31% |  |
| DOTUSDT | 17% | 19% | 0% | 34% |  |
| FILUSDT | 16% | 19% | 0% | 35% |  |
| AAVEUSDT | 16% | 17% | 0% | 33% |  |
| ETCUSDT | 16% | 17% | 0% | 32% |  |
| 1000PEPEUSDT | 16% | 20% | 0% | 35% |  |
| SUIUSDT | 15% | 17% | 0% | 30% |  |
| INJUSDT | 15% | 17% | 0% | 33% |  |
| SOLUSDT | 15% | 17% | 0% | 30% |  |
| LINKUSDT | 15% | 18% | 0% | 33% |  |
| WIFUSDT | 15% | 19% | 0% | 30% |  |
| BCHUSDT | 15% | 17% | 0% | 30% |  |
| DOGEUSDT | 15% | 16% | 0% | 32% |  |
| TRXUSDT | 14% | 16% | 0% | 27% |  |
| APTUSDT | 14% | 19% | 26% | 0% |  |
| UNIUSDT | 14% | 17% | 0% | 28% |  |
| LTCUSDT | 14% | 19% | 26% | 0% |  |
| SEIUSDT | 14% | 15% | 25% | 0% |  |
| AVAXUSDT | 14% | 17% | 24% | 0% |  |
| TIAUSDT | 14% | 16% | 0% | 32% |  |
| ATOMUSDT | 14% | 15% | 25% | 0% |  |
| XLMUSDT | 14% | 16% | 26% | 0% |  |
| ADAUSDT | 13% | 16% | 26% | 0% |  |
| HBARUSDT | 13% | 17% | 0% | 27% |  |
| OPUSDT | 13% | 18% | 25% | 0% |  |
| NEARUSDT | 13% | 14% | 25% | 0% |  |
| ARBUSDT | 13% | 17% | 0% | 30% |  |
