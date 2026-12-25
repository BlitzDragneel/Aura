# Fast scouts (15-minute candles, 4-hour horizon) — forward record

Updated 2026-12-25 02:01 UTC. Predictions so far: 4421; scored (horizon passed): 4301. Current models trained to 2026-11-03; historical rows may use earlier models. Every prediction is written before its outcome is known. Information only: no bot trades these.


Prospective paper markouts: prospective_fastup_summary.json (separate hashed model cohorts; no real fills).
| Scout | forward AUC | flagged calls | hit rate when flagged | base rate | paper P&L of flags after costs |
|---|---|---|---|---|---|
| UpScout | 0.636 | 82 | 46.3% | 13.2% | +73 bp/trade |
| DownScout | 0.621 | 87 | 33.3% | 17.2% | -55 bp/trade |

Skill is real only if forward AUC stays above 0.55 and flagged hit rates stay above the base rate over hundreds of scored calls (history: UpScout AUC 0.61, DownScout 0.57 in 2025–26).

## Latest call (2026-12-25T01:45 UTC)

| coin | P(up move 4h) | P(down move 4h) | P(trend turns up) | P(trend turns down) | flags |
|---|---|---|---|---|---|
| XLMUSDT | 15% | 7% | 0% | 23% |  |
| BTCUSDT | 13% | 7% | 0% | 23% |  |
| HBARUSDT | 13% | 6% | 0% | 21% |  |
| XRPUSDT | 12% | 6% | 0% | 22% |  |
| ATOMUSDT | 12% | 6% | 0% | 21% |  |
| TRXUSDT | 12% | 7% | 29% | 0% |  |
| ETHUSDT | 11% | 6% | 0% | 21% |  |
| SEIUSDT | 11% | 7% | 0% | 21% |  |
| SOLUSDT | 10% | 6% | 0% | 20% |  |
| BCHUSDT | 10% | 6% | 0% | 20% |  |
| ADAUSDT | 10% | 6% | 0% | 21% |  |
| BNBUSDT | 10% | 7% | 0% | 20% |  |
| APTUSDT | 10% | 6% | 0% | 21% |  |
| LINKUSDT | 10% | 5% | 0% | 18% |  |
| SUIUSDT | 10% | 5% | 0% | 18% |  |
| UNIUSDT | 10% | 6% | 0% | 19% |  |
| DOGEUSDT | 10% | 7% | 0% | 20% |  |
| ETCUSDT | 9% | 6% | 0% | 20% |  |
| AAVEUSDT | 9% | 5% | 0% | 18% |  |
| AVAXUSDT | 9% | 5% | 0% | 20% |  |
| FILUSDT | 9% | 7% | 0% | 20% |  |
| LTCUSDT | 9% | 5% | 0% | 18% |  |
| NEARUSDT | 9% | 5% | 0% | 18% |  |
| WIFUSDT | 9% | 5% | 0% | 21% |  |
| DOTUSDT | 8% | 6% | 0% | 18% |  |
| OPUSDT | 8% | 6% | 0% | 19% |  |
| 1000PEPEUSDT | 8% | 6% | 0% | 18% |  |
| INJUSDT | 8% | 5% | 0% | 18% |  |
| TIAUSDT | 8% | 5% | 0% | 20% |  |
| ARBUSDT | 6% | 5% | 0% | 19% |  |
