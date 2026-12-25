# Fast scouts (15-minute candles, 4-hour horizon) — forward record

Updated 2026-12-25 01:01 UTC. Predictions so far: 4391; scored (horizon passed): 4241. Current models trained to 2026-11-03; historical rows may use earlier models. Every prediction is written before its outcome is known. Information only: no bot trades these.


Prospective paper markouts: prospective_fastup_summary.json (separate hashed model cohorts; no real fills).
| Scout | forward AUC | flagged calls | hit rate when flagged | base rate | paper P&L of flags after costs |
|---|---|---|---|---|---|
| UpScout | 0.646 | 82 | 46.3% | 12.7% | +73 bp/trade |
| DownScout | 0.620 | 87 | 33.3% | 17.5% | -55 bp/trade |

Skill is real only if forward AUC stays above 0.55 and flagged hit rates stay above the base rate over hundreds of scored calls (history: UpScout AUC 0.61, DownScout 0.57 in 2025–26).

## Latest call (2026-12-25T00:45 UTC)

| coin | P(up move 4h) | P(down move 4h) | P(trend turns up) | P(trend turns down) | flags |
|---|---|---|---|---|---|
| BTCUSDT | 14% | 7% | 0% | 26% |  |
| XLMUSDT | 14% | 6% | 0% | 23% |  |
| BNBUSDT | 13% | 7% | 0% | 24% |  |
| ETCUSDT | 13% | 8% | 0% | 23% |  |
| XRPUSDT | 13% | 7% | 0% | 24% |  |
| TRXUSDT | 12% | 6% | 27% | 0% |  |
| HBARUSDT | 12% | 5% | 0% | 22% |  |
| ATOMUSDT | 12% | 7% | 0% | 25% |  |
| SOLUSDT | 12% | 7% | 0% | 24% |  |
| FILUSDT | 12% | 7% | 0% | 22% |  |
| BCHUSDT | 11% | 7% | 0% | 22% |  |
| NEARUSDT | 11% | 7% | 0% | 23% |  |
| SEIUSDT | 11% | 6% | 0% | 21% |  |
| LINKUSDT | 11% | 5% | 0% | 22% |  |
| AVAXUSDT | 11% | 5% | 0% | 20% |  |
| DOGEUSDT | 10% | 7% | 0% | 22% |  |
| SUIUSDT | 10% | 5% | 0% | 20% |  |
| LTCUSDT | 10% | 6% | 0% | 21% |  |
| ETHUSDT | 10% | 6% | 0% | 22% |  |
| ADAUSDT | 10% | 6% | 0% | 20% |  |
| 1000PEPEUSDT | 10% | 6% | 0% | 20% |  |
| AAVEUSDT | 10% | 5% | 0% | 22% |  |
| DOTUSDT | 10% | 6% | 0% | 21% |  |
| WIFUSDT | 10% | 4% | 0% | 20% |  |
| OPUSDT | 9% | 5% | 0% | 21% |  |
| INJUSDT | 9% | 5% | 0% | 19% |  |
| APTUSDT | 9% | 4% | 0% | 19% |  |
| UNIUSDT | 9% | 5% | 0% | 20% |  |
| TIAUSDT | 9% | 4% | 0% | 19% |  |
| ARBUSDT | 9% | 5% | 0% | 19% |  |
