# Fast scouts (15-minute candles, 4-hour horizon) — forward record

Updated 2026-12-26 08:30 UTC. Predictions so far: 5501; scored (horizon passed): 5351. Current models trained to 2026-11-03; historical rows may use earlier models. Every prediction is written before its outcome is known. Information only: no bot trades these.


Prospective paper markouts: prospective_fastup_summary.json (separate hashed model cohorts; no real fills).
| Scout | forward AUC | flagged calls | hit rate when flagged | base rate | paper P&L of flags after costs |
|---|---|---|---|---|---|
| UpScout | 0.614 | 82 | 46.3% | 12.0% | +73 bp/trade |
| DownScout | 0.643 | 87 | 33.3% | 17.5% | -55 bp/trade |

Skill is real only if forward AUC stays above 0.55 and flagged hit rates stay above the base rate over hundreds of scored calls (history: UpScout AUC 0.61, DownScout 0.57 in 2025–26).

## Latest call (2026-12-26T08:15 UTC)

| coin | P(up move 4h) | P(down move 4h) | P(trend turns up) | P(trend turns down) | flags |
|---|---|---|---|---|---|
| TRXUSDT | 7% | 6% | 25% | 0% |  |
| HBARUSDT | 7% | 8% | 0% | 25% |  |
| APTUSDT | 7% | 7% | 20% | 0% |  |
| NEARUSDT | 6% | 7% | 23% | 0% |  |
| BNBUSDT | 6% | 6% | 0% | 21% |  |
| DOTUSDT | 6% | 7% | 20% | 0% |  |
| UNIUSDT | 6% | 6% | 0% | 19% |  |
| INJUSDT | 6% | 6% | 21% | 0% |  |
| ARBUSDT | 6% | 6% | 21% | 0% |  |
| BCHUSDT | 6% | 6% | 0% | 21% |  |
| FILUSDT | 6% | 7% | 18% | 0% |  |
| ATOMUSDT | 6% | 6% | 21% | 0% |  |
| SUIUSDT | 5% | 5% | 18% | 0% |  |
| OPUSDT | 5% | 6% | 21% | 0% |  |
| LINKUSDT | 5% | 6% | 0% | 17% |  |
| TIAUSDT | 5% | 6% | 19% | 0% |  |
| AVAXUSDT | 5% | 7% | 0% | 18% |  |
| ETCUSDT | 5% | 6% | 17% | 0% |  |
| SEIUSDT | 5% | 5% | 0% | 17% |  |
| ETHUSDT | 5% | 5% | 0% | 17% |  |
| WIFUSDT | 4% | 6% | 18% | 0% |  |
| ADAUSDT | 4% | 6% | 0% | 17% |  |
| LTCUSDT | 4% | 5% | 0% | 17% |  |
| AAVEUSDT | 4% | 5% | 0% | 17% |  |
| BTCUSDT | 4% | 5% | 0% | 15% |  |
| XRPUSDT | 4% | 4% | 0% | 14% |  |
| SOLUSDT | 4% | 5% | 0% | 13% |  |
| DOGEUSDT | 3% | 5% | 0% | 16% |  |
| XLMUSDT | 3% | 5% | 15% | 0% |  |
| 1000PEPEUSDT | 3% | 4% | 0% | 15% |  |
