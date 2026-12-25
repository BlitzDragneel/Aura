# Fast scouts (15-minute candles, 4-hour horizon) — forward record

Updated 2026-12-25 02:22 UTC. Predictions so far: 4451; scored (horizon passed): 4301. Current models trained to 2026-11-03; historical rows may use earlier models. Every prediction is written before its outcome is known. Information only: no bot trades these.


Prospective paper markouts: prospective_fastup_summary.json (separate hashed model cohorts; no real fills).
| Scout | forward AUC | flagged calls | hit rate when flagged | base rate | paper P&L of flags after costs |
|---|---|---|---|---|---|
| UpScout | 0.636 | 82 | 46.3% | 13.2% | +73 bp/trade |
| DownScout | 0.621 | 87 | 33.3% | 17.2% | -55 bp/trade |

Skill is real only if forward AUC stays above 0.55 and flagged hit rates stay above the base rate over hundreds of scored calls (history: UpScout AUC 0.61, DownScout 0.57 in 2025–26).

## Latest call (2026-12-25T02:00 UTC)

| coin | P(up move 4h) | P(down move 4h) | P(trend turns up) | P(trend turns down) | flags |
|---|---|---|---|---|---|
| XLMUSDT | 15% | 9% | 0% | 26% |  |
| HBARUSDT | 12% | 6% | 0% | 22% |  |
| XRPUSDT | 12% | 5% | 0% | 22% |  |
| SEIUSDT | 12% | 8% | 0% | 24% |  |
| BTCUSDT | 12% | 6% | 0% | 23% |  |
| APTUSDT | 11% | 8% | 0% | 23% |  |
| ATOMUSDT | 11% | 8% | 0% | 23% |  |
| BNBUSDT | 10% | 7% | 0% | 21% |  |
| TRXUSDT | 10% | 6% | 29% | 0% |  |
| SOLUSDT | 10% | 5% | 0% | 20% |  |
| ETHUSDT | 10% | 6% | 0% | 21% |  |
| BCHUSDT | 10% | 6% | 0% | 19% |  |
| ADAUSDT | 10% | 6% | 0% | 21% |  |
| ETCUSDT | 10% | 6% | 0% | 21% |  |
| FILUSDT | 10% | 7% | 0% | 20% |  |
| AVAXUSDT | 10% | 6% | 27% | 0% |  |
| UNIUSDT | 9% | 6% | 0% | 20% |  |
| SUIUSDT | 9% | 5% | 0% | 19% |  |
| OPUSDT | 9% | 7% | 0% | 21% |  |
| DOTUSDT | 9% | 6% | 0% | 22% |  |
| NEARUSDT | 9% | 5% | 0% | 19% |  |
| AAVEUSDT | 9% | 5% | 0% | 19% |  |
| LINKUSDT | 9% | 5% | 0% | 19% |  |
| LTCUSDT | 9% | 5% | 0% | 17% |  |
| WIFUSDT | 9% | 5% | 23% | 0% |  |
| DOGEUSDT | 8% | 7% | 0% | 20% |  |
| TIAUSDT | 8% | 6% | 0% | 17% |  |
| INJUSDT | 8% | 5% | 23% | 0% |  |
| 1000PEPEUSDT | 8% | 7% | 24% | 0% |  |
| ARBUSDT | 6% | 6% | 23% | 0% |  |
