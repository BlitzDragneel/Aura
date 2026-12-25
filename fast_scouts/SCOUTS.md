# Fast scouts (15-minute candles, 4-hour horizon) — forward record

Updated 2026-12-25 10:01 UTC. Predictions so far: 4721; scored (horizon passed): 4571. Current models trained to 2026-11-03; historical rows may use earlier models. Every prediction is written before its outcome is known. Information only: no bot trades these.


Prospective paper markouts: prospective_fastup_summary.json (separate hashed model cohorts; no real fills).
| Scout | forward AUC | flagged calls | hit rate when flagged | base rate | paper P&L of flags after costs |
|---|---|---|---|---|---|
| UpScout | 0.625 | 82 | 46.3% | 13.1% | +73 bp/trade |
| DownScout | 0.639 | 87 | 33.3% | 16.2% | -55 bp/trade |

Skill is real only if forward AUC stays above 0.55 and flagged hit rates stay above the base rate over hundreds of scored calls (history: UpScout AUC 0.61, DownScout 0.57 in 2025–26).

## Latest call (2026-12-25T09:45 UTC)

| coin | P(up move 4h) | P(down move 4h) | P(trend turns up) | P(trend turns down) | flags |
|---|---|---|---|---|---|
| BTCUSDT | 19% | 17% | 0% | 29% |  |
| BNBUSDT | 19% | 15% | 0% | 30% |  |
| TRXUSDT | 18% | 12% | 0% | 20% |  |
| SUIUSDT | 17% | 15% | 0% | 30% |  |
| DOTUSDT | 17% | 14% | 0% | 31% |  |
| ETCUSDT | 17% | 14% | 0% | 31% |  |
| ETHUSDT | 16% | 14% | 0% | 30% |  |
| BCHUSDT | 16% | 14% | 0% | 31% |  |
| AVAXUSDT | 16% | 12% | 0% | 29% |  |
| SEIUSDT | 16% | 13% | 0% | 30% |  |
| TIAUSDT | 16% | 12% | 0% | 30% |  |
| SOLUSDT | 15% | 12% | 0% | 30% |  |
| LINKUSDT | 15% | 12% | 0% | 28% |  |
| XLMUSDT | 15% | 13% | 24% | 0% |  |
| ADAUSDT | 15% | 12% | 0% | 30% |  |
| 1000PEPEUSDT | 15% | 11% | 0% | 28% |  |
| AAVEUSDT | 14% | 12% | 0% | 29% |  |
| OPUSDT | 14% | 12% | 0% | 26% |  |
| XRPUSDT | 14% | 12% | 0% | 27% |  |
| WIFUSDT | 14% | 13% | 0% | 30% |  |
| DOGEUSDT | 14% | 11% | 0% | 28% |  |
| LTCUSDT | 14% | 11% | 0% | 24% |  |
| APTUSDT | 13% | 11% | 0% | 26% |  |
| FILUSDT | 13% | 11% | 0% | 28% |  |
| UNIUSDT | 13% | 10% | 0% | 24% |  |
| HBARUSDT | 13% | 10% | 25% | 0% |  |
| ATOMUSDT | 13% | 10% | 0% | 24% |  |
| NEARUSDT | 12% | 9% | 0% | 26% |  |
| INJUSDT | 12% | 11% | 0% | 27% |  |
| ARBUSDT | 11% | 11% | 0% | 26% |  |
