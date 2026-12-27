# Fast scouts (15-minute candles, 4-hour horizon) — forward record

Updated 2026-12-27 12:01 UTC. Predictions so far: 6461; scored (horizon passed): 6311. Current models trained to 2026-11-03; historical rows may use earlier models. Every prediction is written before its outcome is known. Information only: no bot trades these.


Prospective paper markouts: prospective_fastup_summary.json (separate hashed model cohorts; no real fills).
| Scout | forward AUC | flagged calls | hit rate when flagged | base rate | paper P&L of flags after costs |
|---|---|---|---|---|---|
| UpScout | 0.615 | 82 | 46.3% | 11.2% | +73 bp/trade |
| DownScout | 0.673 | 87 | 33.3% | 15.3% | -55 bp/trade |

Skill is real only if forward AUC stays above 0.55 and flagged hit rates stay above the base rate over hundreds of scored calls (history: UpScout AUC 0.61, DownScout 0.57 in 2025–26).

## Latest call (2026-12-27T11:45 UTC)

| coin | P(up move 4h) | P(down move 4h) | P(trend turns up) | P(trend turns down) | flags |
|---|---|---|---|---|---|
| TRXUSDT | 19% | 20% | 0% | 31% |  |
| BTCUSDT | 18% | 20% | 0% | 34% |  |
| XRPUSDT | 16% | 18% | 25% | 0% |  |
| ETHUSDT | 16% | 19% | 25% | 0% |  |
| BNBUSDT | 16% | 18% | 25% | 0% |  |
| SOLUSDT | 16% | 18% | 25% | 0% |  |
| LINKUSDT | 15% | 19% | 0% | 31% |  |
| UNIUSDT | 15% | 23% | 0% | 35% |  |
| DOGEUSDT | 15% | 21% | 28% | 0% |  |
| HBARUSDT | 15% | 19% | 0% | 33% |  |
| LTCUSDT | 14% | 20% | 0% | 35% |  |
| BCHUSDT | 13% | 16% | 25% | 0% |  |
| SUIUSDT | 13% | 17% | 25% | 0% |  |
| AAVEUSDT | 13% | 17% | 28% | 0% |  |
| AVAXUSDT | 13% | 18% | 27% | 0% |  |
| ADAUSDT | 13% | 19% | 28% | 0% |  |
| APTUSDT | 13% | 17% | 28% | 0% |  |
| 1000PEPEUSDT | 13% | 16% | 26% | 0% |  |
| ETCUSDT | 13% | 17% | 30% | 0% |  |
| XLMUSDT | 12% | 19% | 27% | 0% |  |
| OPUSDT | 12% | 20% | 27% | 0% |  |
| INJUSDT | 12% | 16% | 25% | 0% |  |
| FILUSDT | 12% | 17% | 0% | 30% |  |
| WIFUSDT | 12% | 18% | 28% | 0% |  |
| DOTUSDT | 12% | 21% | 25% | 0% |  |
| TIAUSDT | 12% | 16% | 26% | 0% |  |
| SEIUSDT | 12% | 17% | 25% | 0% |  |
| NEARUSDT | 11% | 17% | 24% | 0% |  |
| ARBUSDT | 11% | 17% | 24% | 0% |  |
| ATOMUSDT | 11% | 13% | 24% | 0% |  |
