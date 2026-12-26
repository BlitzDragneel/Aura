# Fast scouts (15-minute candles, 4-hour horizon) — forward record

Updated 2026-12-26 16:01 UTC. Predictions so far: 5741; scored (horizon passed): 5621. Current models trained to 2026-11-03; historical rows may use earlier models. Every prediction is written before its outcome is known. Information only: no bot trades these.


Prospective paper markouts: prospective_fastup_summary.json (separate hashed model cohorts; no real fills).
| Scout | forward AUC | flagged calls | hit rate when flagged | base rate | paper P&L of flags after costs |
|---|---|---|---|---|---|
| UpScout | 0.625 | 82 | 46.3% | 11.5% | +73 bp/trade |
| DownScout | 0.655 | 87 | 33.3% | 16.7% | -55 bp/trade |

Skill is real only if forward AUC stays above 0.55 and flagged hit rates stay above the base rate over hundreds of scored calls (history: UpScout AUC 0.61, DownScout 0.57 in 2025–26).

## Latest call (2026-12-26T15:45 UTC)

| coin | P(up move 4h) | P(down move 4h) | P(trend turns up) | P(trend turns down) | flags |
|---|---|---|---|---|---|
| HBARUSDT | 11% | 8% | 0% | 23% |  |
| XLMUSDT | 9% | 8% | 0% | 20% |  |
| AVAXUSDT | 9% | 9% | 0% | 21% |  |
| UNIUSDT | 8% | 6% | 0% | 19% |  |
| WIFUSDT | 8% | 8% | 0% | 20% |  |
| ADAUSDT | 7% | 7% | 0% | 19% |  |
| XRPUSDT | 7% | 6% | 0% | 17% |  |
| NEARUSDT | 7% | 6% | 20% | 0% |  |
| SUIUSDT | 7% | 8% | 20% | 0% |  |
| LTCUSDT | 7% | 7% | 0% | 19% |  |
| APTUSDT | 7% | 7% | 0% | 18% |  |
| OPUSDT | 7% | 6% | 0% | 18% |  |
| DOTUSDT | 7% | 8% | 0% | 20% |  |
| INJUSDT | 6% | 6% | 0% | 20% |  |
| AAVEUSDT | 6% | 6% | 0% | 18% |  |
| BNBUSDT | 6% | 6% | 0% | 16% |  |
| BCHUSDT | 6% | 6% | 0% | 18% |  |
| TIAUSDT | 6% | 6% | 0% | 17% |  |
| TRXUSDT | 6% | 6% | 0% | 16% |  |
| BTCUSDT | 6% | 5% | 0% | 15% |  |
| LINKUSDT | 6% | 6% | 0% | 16% |  |
| ETHUSDT | 6% | 5% | 0% | 16% |  |
| SEIUSDT | 6% | 6% | 20% | 0% |  |
| ARBUSDT | 6% | 6% | 0% | 18% |  |
| ETCUSDT | 6% | 7% | 0% | 17% |  |
| SOLUSDT | 6% | 7% | 0% | 16% |  |
| ATOMUSDT | 6% | 8% | 0% | 20% |  |
| DOGEUSDT | 5% | 7% | 0% | 17% |  |
| FILUSDT | 5% | 6% | 20% | 0% |  |
| 1000PEPEUSDT | 5% | 6% | 0% | 17% |  |
