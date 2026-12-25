# Fast scouts (15-minute candles, 4-hour horizon) — forward record

Updated 2026-12-25 20:01 UTC. Predictions so far: 5051; scored (horizon passed): 4901. Current models trained to 2026-11-03; historical rows may use earlier models. Every prediction is written before its outcome is known. Information only: no bot trades these.


Prospective paper markouts: prospective_fastup_summary.json (separate hashed model cohorts; no real fills).
| Scout | forward AUC | flagged calls | hit rate when flagged | base rate | paper P&L of flags after costs |
|---|---|---|---|---|---|
| UpScout | 0.605 | 82 | 46.3% | 12.7% | +73 bp/trade |
| DownScout | 0.660 | 87 | 33.3% | 17.0% | -55 bp/trade |

Skill is real only if forward AUC stays above 0.55 and flagged hit rates stay above the base rate over hundreds of scored calls (history: UpScout AUC 0.61, DownScout 0.57 in 2025–26).

## Latest call (2026-12-25T19:45 UTC)

| coin | P(up move 4h) | P(down move 4h) | P(trend turns up) | P(trend turns down) | flags |
|---|---|---|---|---|---|
| TRXUSDT | 9% | 6% | 0% | 18% |  |
| ATOMUSDT | 8% | 6% | 0% | 20% |  |
| TIAUSDT | 7% | 5% | 0% | 18% |  |
| FILUSDT | 7% | 5% | 26% | 0% |  |
| OPUSDT | 7% | 6% | 24% | 0% |  |
| SEIUSDT | 7% | 5% | 0% | 16% |  |
| ETCUSDT | 7% | 5% | 24% | 0% |  |
| DOGEUSDT | 7% | 5% | 23% | 0% |  |
| 1000PEPEUSDT | 7% | 5% | 22% | 0% |  |
| DOTUSDT | 7% | 5% | 27% | 0% |  |
| SUIUSDT | 7% | 5% | 23% | 0% |  |
| BNBUSDT | 7% | 5% | 0% | 15% |  |
| LINKUSDT | 6% | 5% | 22% | 0% |  |
| LTCUSDT | 6% | 6% | 29% | 0% |  |
| AAVEUSDT | 6% | 4% | 24% | 0% |  |
| XRPUSDT | 6% | 5% | 0% | 16% |  |
| BTCUSDT | 6% | 4% | 0% | 13% |  |
| ETHUSDT | 6% | 5% | 0% | 12% |  |
| BCHUSDT | 6% | 4% | 0% | 15% |  |
| AVAXUSDT | 6% | 5% | 20% | 0% |  |
| SOLUSDT | 6% | 5% | 0% | 12% |  |
| INJUSDT | 6% | 4% | 0% | 13% |  |
| UNIUSDT | 6% | 4% | 21% | 0% |  |
| NEARUSDT | 6% | 5% | 0% | 14% |  |
| APTUSDT | 6% | 4% | 20% | 0% |  |
| WIFUSDT | 6% | 4% | 20% | 0% |  |
| ARBUSDT | 5% | 4% | 0% | 13% |  |
| ADAUSDT | 5% | 4% | 21% | 0% |  |
| HBARUSDT | 5% | 4% | 0% | 11% |  |
| XLMUSDT | 5% | 4% | 19% | 0% |  |
