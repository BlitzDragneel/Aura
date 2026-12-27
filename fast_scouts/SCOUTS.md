# Fast scouts (15-minute candles, 4-hour horizon) — forward record

Updated 2026-12-27 04:01 UTC. Predictions so far: 6191; scored (horizon passed): 6041. Current models trained to 2026-11-03; historical rows may use earlier models. Every prediction is written before its outcome is known. Information only: no bot trades these.


Prospective paper markouts: prospective_fastup_summary.json (separate hashed model cohorts; no real fills).
| Scout | forward AUC | flagged calls | hit rate when flagged | base rate | paper P&L of flags after costs |
|---|---|---|---|---|---|
| UpScout | 0.636 | 82 | 46.3% | 10.8% | +73 bp/trade |
| DownScout | 0.665 | 87 | 33.3% | 15.9% | -55 bp/trade |

Skill is real only if forward AUC stays above 0.55 and flagged hit rates stay above the base rate over hundreds of scored calls (history: UpScout AUC 0.61, DownScout 0.57 in 2025–26).

## Latest call (2026-12-27T03:45 UTC)

| coin | P(up move 4h) | P(down move 4h) | P(trend turns up) | P(trend turns down) | flags |
|---|---|---|---|---|---|
| TRXUSDT | 14% | 10% | 0% | 24% |  |
| ATOMUSDT | 10% | 12% | 25% | 0% |  |
| 1000PEPEUSDT | 9% | 10% | 23% | 0% |  |
| UNIUSDT | 9% | 9% | 23% | 0% |  |
| AVAXUSDT | 9% | 8% | 26% | 0% |  |
| WIFUSDT | 9% | 8% | 25% | 0% |  |
| SUIUSDT | 8% | 8% | 23% | 0% |  |
| BCHUSDT | 8% | 8% | 17% | 0% |  |
| SOLUSDT | 8% | 8% | 23% | 0% |  |
| ETCUSDT | 8% | 9% | 23% | 0% |  |
| XLMUSDT | 8% | 8% | 24% | 0% |  |
| APTUSDT | 8% | 8% | 25% | 0% |  |
| HBARUSDT | 8% | 9% | 24% | 0% |  |
| ADAUSDT | 8% | 8% | 22% | 0% |  |
| BNBUSDT | 8% | 8% | 17% | 0% |  |
| NEARUSDT | 8% | 8% | 20% | 0% |  |
| OPUSDT | 7% | 7% | 24% | 0% |  |
| TIAUSDT | 7% | 7% | 22% | 0% |  |
| XRPUSDT | 7% | 9% | 19% | 0% |  |
| INJUSDT | 7% | 8% | 22% | 0% |  |
| AAVEUSDT | 7% | 8% | 20% | 0% |  |
| ARBUSDT | 7% | 8% | 23% | 0% |  |
| SEIUSDT | 7% | 9% | 23% | 0% |  |
| DOGEUSDT | 7% | 8% | 24% | 0% |  |
| FILUSDT | 7% | 7% | 23% | 0% |  |
| DOTUSDT | 7% | 7% | 23% | 0% |  |
| LINKUSDT | 7% | 7% | 20% | 0% |  |
| BTCUSDT | 7% | 6% | 17% | 0% |  |
| LTCUSDT | 6% | 8% | 21% | 0% |  |
| ETHUSDT | 6% | 5% | 16% | 0% |  |
