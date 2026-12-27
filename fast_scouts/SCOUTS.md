# Fast scouts (15-minute candles, 4-hour horizon) — forward record

Updated 2026-12-27 13:01 UTC. Predictions so far: 6491; scored (horizon passed): 6341. Current models trained to 2026-11-03; historical rows may use earlier models. Every prediction is written before its outcome is known. Information only: no bot trades these.


Prospective paper markouts: prospective_fastup_summary.json (separate hashed model cohorts; no real fills).
| Scout | forward AUC | flagged calls | hit rate when flagged | base rate | paper P&L of flags after costs |
|---|---|---|---|---|---|
| UpScout | 0.615 | 82 | 46.3% | 11.2% | +73 bp/trade |
| DownScout | 0.672 | 87 | 33.3% | 15.2% | -55 bp/trade |

Skill is real only if forward AUC stays above 0.55 and flagged hit rates stay above the base rate over hundreds of scored calls (history: UpScout AUC 0.61, DownScout 0.57 in 2025–26).

## Latest call (2026-12-27T12:45 UTC)

| coin | P(up move 4h) | P(down move 4h) | P(trend turns up) | P(trend turns down) | flags |
|---|---|---|---|---|---|
| TRXUSDT | 20% | 17% | 0% | 29% |  |
| LTCUSDT | 17% | 19% | 0% | 35% |  |
| BNBUSDT | 16% | 16% | 29% | 0% |  |
| AAVEUSDT | 16% | 16% | 24% | 0% |  |
| HBARUSDT | 16% | 16% | 0% | 30% |  |
| UNIUSDT | 16% | 19% | 30% | 0% |  |
| BTCUSDT | 15% | 16% | 0% | 29% |  |
| DOGEUSDT | 15% | 20% | 29% | 0% |  |
| XRPUSDT | 15% | 16% | 29% | 0% |  |
| ETHUSDT | 15% | 16% | 26% | 0% |  |
| LINKUSDT | 15% | 16% | 26% | 0% |  |
| SOLUSDT | 14% | 16% | 22% | 0% |  |
| OPUSDT | 14% | 16% | 25% | 0% |  |
| ETCUSDT | 14% | 15% | 0% | 29% |  |
| XLMUSDT | 13% | 17% | 29% | 0% |  |
| 1000PEPEUSDT | 13% | 17% | 20% | 0% |  |
| ADAUSDT | 13% | 17% | 26% | 0% |  |
| WIFUSDT | 13% | 15% | 23% | 0% |  |
| FILUSDT | 13% | 14% | 22% | 0% |  |
| AVAXUSDT | 13% | 16% | 27% | 0% |  |
| SUIUSDT | 13% | 15% | 28% | 0% |  |
| APTUSDT | 13% | 14% | 26% | 0% |  |
| BCHUSDT | 13% | 13% | 28% | 0% |  |
| NEARUSDT | 12% | 15% | 24% | 0% |  |
| DOTUSDT | 12% | 17% | 26% | 0% |  |
| INJUSDT | 12% | 13% | 25% | 0% |  |
| SEIUSDT | 12% | 14% | 20% | 0% |  |
| ARBUSDT | 12% | 16% | 25% | 0% |  |
| TIAUSDT | 11% | 14% | 25% | 0% |  |
| ATOMUSDT | 11% | 12% | 0% | 27% |  |
