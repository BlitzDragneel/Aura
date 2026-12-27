# Fast scouts (15-minute candles, 4-hour horizon) — forward record

Updated 2026-12-27 15:01 UTC. Predictions so far: 6551; scored (horizon passed): 6431. Current models trained to 2026-11-03; historical rows may use earlier models. Every prediction is written before its outcome is known. Information only: no bot trades these.


Prospective paper markouts: prospective_fastup_summary.json (separate hashed model cohorts; no real fills).
| Scout | forward AUC | flagged calls | hit rate when flagged | base rate | paper P&L of flags after costs |
|---|---|---|---|---|---|
| UpScout | 0.613 | 82 | 46.3% | 11.1% | +73 bp/trade |
| DownScout | 0.670 | 87 | 33.3% | 15.2% | -55 bp/trade |

Skill is real only if forward AUC stays above 0.55 and flagged hit rates stay above the base rate over hundreds of scored calls (history: UpScout AUC 0.61, DownScout 0.57 in 2025–26).

## Latest call (2026-12-27T14:45 UTC)

| coin | P(up move 4h) | P(down move 4h) | P(trend turns up) | P(trend turns down) | flags |
|---|---|---|---|---|---|
| TRXUSDT | 20% | 16% | 34% | 0% |  |
| ETHUSDT | 17% | 17% | 26% | 0% |  |
| BTCUSDT | 16% | 16% | 27% | 0% |  |
| BNBUSDT | 16% | 14% | 31% | 0% |  |
| DOGEUSDT | 16% | 20% | 29% | 0% |  |
| LINKUSDT | 16% | 16% | 24% | 0% |  |
| SOLUSDT | 15% | 15% | 25% | 0% |  |
| WIFUSDT | 15% | 18% | 0% | 33% |  |
| HBARUSDT | 15% | 15% | 0% | 32% |  |
| SEIUSDT | 15% | 16% | 28% | 0% |  |
| XRPUSDT | 15% | 15% | 29% | 0% |  |
| ETCUSDT | 15% | 15% | 23% | 0% |  |
| AVAXUSDT | 15% | 16% | 0% | 29% |  |
| OPUSDT | 15% | 16% | 30% | 0% |  |
| BCHUSDT | 15% | 15% | 28% | 0% |  |
| ATOMUSDT | 15% | 15% | 30% | 0% |  |
| LTCUSDT | 14% | 15% | 0% | 31% |  |
| XLMUSDT | 14% | 16% | 28% | 0% |  |
| ADAUSDT | 14% | 18% | 27% | 0% |  |
| 1000PEPEUSDT | 14% | 16% | 27% | 0% |  |
| AAVEUSDT | 14% | 14% | 29% | 0% |  |
| FILUSDT | 14% | 16% | 27% | 0% |  |
| SUIUSDT | 13% | 14% | 27% | 0% |  |
| ARBUSDT | 13% | 16% | 27% | 0% |  |
| UNIUSDT | 13% | 16% | 28% | 0% |  |
| APTUSDT | 13% | 15% | 26% | 0% |  |
| DOTUSDT | 13% | 15% | 27% | 0% |  |
| INJUSDT | 13% | 16% | 26% | 0% |  |
| NEARUSDT | 12% | 16% | 26% | 0% |  |
| TIAUSDT | 12% | 14% | 28% | 0% |  |
