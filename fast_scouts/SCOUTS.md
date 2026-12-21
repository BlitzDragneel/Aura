# Fast scouts (15-minute candles, 4-hour horizon) — forward record

Updated 2026-12-21 16:02 UTC. Predictions so far: 3770; scored (horizon passed): 3741. Current models trained to 2026-11-03; historical rows may use earlier models. Every prediction is written before its outcome is known. Information only: no bot trades these.


Prospective paper markouts: prospective_fastup_summary.json (separate hashed model cohorts; no real fills).
| Scout | forward AUC | flagged calls | hit rate when flagged | base rate | paper P&L of flags after costs |
|---|---|---|---|---|---|
| UpScout | 0.666 | 61 | 62.3% | 12.4% | +201 bp/trade |
| DownScout | 0.631 | 87 | 33.3% | 16.7% | -55 bp/trade |

Skill is real only if forward AUC stays above 0.55 and flagged hit rates stay above the base rate over hundreds of scored calls (history: UpScout AUC 0.61, DownScout 0.57 in 2025–26).

## Latest call (2026-12-21T15:45 UTC)

| coin | P(up move 4h) | P(down move 4h) | P(trend turns up) | P(trend turns down) | flags |
|---|---|---|---|---|---|
| TRXUSDT | 24% | 17% | 0% | 30% | UP |
| OPUSDT | 20% | 19% | 35% | 0% |  |
| ATOMUSDT | 19% | 17% | 33% | 0% |  |
| APTUSDT | 18% | 17% | 34% | 0% |  |
| FILUSDT | 18% | 17% | 33% | 0% |  |
| SEIUSDT | 18% | 15% | 34% | 0% |  |
| BTCUSDT | 17% | 17% | 22% | 0% |  |
| ETCUSDT | 16% | 18% | 33% | 0% |  |
| AAVEUSDT | 16% | 18% | 31% | 0% |  |
| BNBUSDT | 16% | 18% | 23% | 0% |  |
| HBARUSDT | 16% | 16% | 33% | 0% |  |
| XLMUSDT | 16% | 20% | 27% | 0% |  |
| XRPUSDT | 16% | 18% | 30% | 0% |  |
| LINKUSDT | 16% | 16% | 30% | 0% |  |
| WIFUSDT | 16% | 17% | 32% | 0% |  |
| TIAUSDT | 16% | 16% | 31% | 0% |  |
| NEARUSDT | 16% | 17% | 31% | 0% |  |
| ETHUSDT | 16% | 17% | 28% | 0% |  |
| UNIUSDT | 15% | 18% | 29% | 0% |  |
| DOGEUSDT | 15% | 16% | 25% | 0% |  |
| DOTUSDT | 15% | 16% | 32% | 0% |  |
| LTCUSDT | 15% | 18% | 0% | 33% |  |
| SUIUSDT | 15% | 16% | 29% | 0% |  |
| AVAXUSDT | 14% | 17% | 28% | 0% |  |
| BCHUSDT | 14% | 17% | 30% | 0% |  |
| SOLUSDT | 14% | 17% | 24% | 0% |  |
| ADAUSDT | 13% | 18% | 26% | 0% |  |
| INJUSDT | 11% | 15% | 28% | 0% |  |
| ARBUSDT | 11% | 15% | 30% | 0% |  |
