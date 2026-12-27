# Fast scouts (15-minute candles, 4-hour horizon) — forward record

Updated 2026-12-27 11:01 UTC. Predictions so far: 6431; scored (horizon passed): 6281. Current models trained to 2026-11-03; historical rows may use earlier models. Every prediction is written before its outcome is known. Information only: no bot trades these.


Prospective paper markouts: prospective_fastup_summary.json (separate hashed model cohorts; no real fills).
| Scout | forward AUC | flagged calls | hit rate when flagged | base rate | paper P&L of flags after costs |
|---|---|---|---|---|---|
| UpScout | 0.615 | 82 | 46.3% | 11.2% | +73 bp/trade |
| DownScout | 0.672 | 87 | 33.3% | 15.4% | -55 bp/trade |

Skill is real only if forward AUC stays above 0.55 and flagged hit rates stay above the base rate over hundreds of scored calls (history: UpScout AUC 0.61, DownScout 0.57 in 2025–26).

## Latest call (2026-12-27T10:45 UTC)

| coin | P(up move 4h) | P(down move 4h) | P(trend turns up) | P(trend turns down) | flags |
|---|---|---|---|---|---|
| TRXUSDT | 17% | 18% | 0% | 31% |  |
| LTCUSDT | 14% | 19% | 0% | 34% |  |
| BTCUSDT | 14% | 16% | 0% | 29% |  |
| BNBUSDT | 13% | 16% | 22% | 0% |  |
| ETHUSDT | 13% | 18% | 0% | 30% |  |
| HBARUSDT | 13% | 17% | 0% | 30% |  |
| UNIUSDT | 13% | 17% | 0% | 32% |  |
| OPUSDT | 12% | 18% | 0% | 29% |  |
| XRPUSDT | 12% | 16% | 0% | 28% |  |
| AAVEUSDT | 12% | 15% | 0% | 27% |  |
| LINKUSDT | 12% | 16% | 0% | 29% |  |
| 1000PEPEUSDT | 12% | 16% | 0% | 28% |  |
| DOGEUSDT | 12% | 18% | 0% | 28% |  |
| SUIUSDT | 12% | 15% | 0% | 27% |  |
| ATOMUSDT | 12% | 17% | 0% | 31% |  |
| WIFUSDT | 12% | 17% | 0% | 30% |  |
| ADAUSDT | 11% | 18% | 24% | 0% |  |
| BCHUSDT | 11% | 15% | 0% | 26% |  |
| FILUSDT | 11% | 16% | 0% | 30% |  |
| SOLUSDT | 11% | 15% | 0% | 28% |  |
| XLMUSDT | 11% | 18% | 0% | 31% |  |
| INJUSDT | 11% | 18% | 25% | 0% |  |
| AVAXUSDT | 11% | 15% | 0% | 28% |  |
| ETCUSDT | 11% | 16% | 0% | 28% |  |
| APTUSDT | 11% | 16% | 0% | 30% |  |
| TIAUSDT | 11% | 15% | 0% | 28% |  |
| ARBUSDT | 11% | 17% | 0% | 28% |  |
| DOTUSDT | 11% | 16% | 24% | 0% |  |
| SEIUSDT | 11% | 16% | 22% | 0% |  |
| NEARUSDT | 11% | 16% | 22% | 0% |  |
