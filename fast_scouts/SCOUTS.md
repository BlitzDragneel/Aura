# Fast scouts (15-minute candles, 4-hour horizon) — forward record

Updated 2026-12-26 08:01 UTC. Predictions so far: 5471; scored (horizon passed): 5351. Current models trained to 2026-11-03; historical rows may use earlier models. Every prediction is written before its outcome is known. Information only: no bot trades these.


Prospective paper markouts: prospective_fastup_summary.json (separate hashed model cohorts; no real fills).
| Scout | forward AUC | flagged calls | hit rate when flagged | base rate | paper P&L of flags after costs |
|---|---|---|---|---|---|
| UpScout | 0.614 | 82 | 46.3% | 12.0% | +73 bp/trade |
| DownScout | 0.643 | 87 | 33.3% | 17.5% | -55 bp/trade |

Skill is real only if forward AUC stays above 0.55 and flagged hit rates stay above the base rate over hundreds of scored calls (history: UpScout AUC 0.61, DownScout 0.57 in 2025–26).

## Latest call (2026-12-26T07:45 UTC)

| coin | P(up move 4h) | P(down move 4h) | P(trend turns up) | P(trend turns down) | flags |
|---|---|---|---|---|---|
| NEARUSDT | 9% | 9% | 25% | 0% |  |
| ARBUSDT | 7% | 7% | 23% | 0% |  |
| TRXUSDT | 7% | 6% | 0% | 15% |  |
| BNBUSDT | 7% | 7% | 0% | 23% |  |
| INJUSDT | 7% | 6% | 22% | 0% |  |
| OPUSDT | 7% | 6% | 22% | 0% |  |
| DOTUSDT | 6% | 7% | 21% | 0% |  |
| TIAUSDT | 6% | 6% | 23% | 0% |  |
| APTUSDT | 6% | 7% | 21% | 0% |  |
| HBARUSDT | 6% | 6% | 0% | 21% |  |
| BCHUSDT | 6% | 6% | 19% | 0% |  |
| SUIUSDT | 5% | 6% | 19% | 0% |  |
| FILUSDT | 5% | 6% | 18% | 0% |  |
| ATOMUSDT | 5% | 6% | 22% | 0% |  |
| SEIUSDT | 5% | 5% | 0% | 22% |  |
| UNIUSDT | 5% | 5% | 0% | 18% |  |
| BTCUSDT | 5% | 5% | 18% | 0% |  |
| AVAXUSDT | 5% | 7% | 18% | 0% |  |
| WIFUSDT | 5% | 5% | 19% | 0% |  |
| ADAUSDT | 5% | 6% | 19% | 0% |  |
| LINKUSDT | 5% | 5% | 16% | 0% |  |
| XRPUSDT | 5% | 5% | 0% | 16% |  |
| ETCUSDT | 5% | 7% | 18% | 0% |  |
| DOGEUSDT | 4% | 5% | 17% | 0% |  |
| SOLUSDT | 4% | 6% | 15% | 0% |  |
| ETHUSDT | 4% | 5% | 18% | 0% |  |
| LTCUSDT | 4% | 5% | 18% | 0% |  |
| AAVEUSDT | 4% | 5% | 15% | 0% |  |
| 1000PEPEUSDT | 4% | 5% | 15% | 0% |  |
| XLMUSDT | 4% | 6% | 16% | 0% |  |
