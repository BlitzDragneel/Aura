# Fast scouts (15-minute candles, 4-hour horizon) — forward record

Updated 2026-12-24 21:56 UTC. Predictions so far: 4271; scored (horizon passed): 4121. Current models trained to 2026-11-03; historical rows may use earlier models. Every prediction is written before its outcome is known. Information only: no bot trades these.


Prospective paper markouts: prospective_fastup_summary.json (separate hashed model cohorts; no real fills).
| Scout | forward AUC | flagged calls | hit rate when flagged | base rate | paper P&L of flags after costs |
|---|---|---|---|---|---|
| UpScout | 0.653 | 80 | 47.5% | 12.3% | +80 bp/trade |
| DownScout | 0.618 | 87 | 33.3% | 17.8% | -55 bp/trade |

Skill is real only if forward AUC stays above 0.55 and flagged hit rates stay above the base rate over hundreds of scored calls (history: UpScout AUC 0.61, DownScout 0.57 in 2025–26).

## Latest call (2026-12-24T21:30 UTC)

| coin | P(up move 4h) | P(down move 4h) | P(trend turns up) | P(trend turns down) | flags |
|---|---|---|---|---|---|
| XLMUSDT | 13% | 11% | 26% | 0% |  |
| BNBUSDT | 13% | 12% | 24% | 0% |  |
| DOTUSDT | 12% | 10% | 31% | 0% |  |
| ETCUSDT | 12% | 11% | 24% | 0% |  |
| XRPUSDT | 11% | 11% | 24% | 0% |  |
| LTCUSDT | 11% | 12% | 19% | 0% |  |
| LINKUSDT | 10% | 10% | 22% | 0% |  |
| BTCUSDT | 10% | 11% | 24% | 0% |  |
| ETHUSDT | 10% | 10% | 20% | 0% |  |
| BCHUSDT | 10% | 11% | 21% | 0% |  |
| WIFUSDT | 10% | 10% | 20% | 0% |  |
| FILUSDT | 10% | 10% | 26% | 0% |  |
| HBARUSDT | 10% | 10% | 23% | 0% |  |
| AAVEUSDT | 9% | 10% | 20% | 0% |  |
| TRXUSDT | 9% | 13% | 22% | 0% |  |
| ARBUSDT | 9% | 9% | 21% | 0% |  |
| DOGEUSDT | 9% | 10% | 21% | 0% |  |
| SUIUSDT | 9% | 10% | 19% | 0% |  |
| SEIUSDT | 9% | 10% | 21% | 0% |  |
| AVAXUSDT | 9% | 10% | 22% | 0% |  |
| SOLUSDT | 9% | 10% | 20% | 0% |  |
| APTUSDT | 9% | 10% | 23% | 0% |  |
| ADAUSDT | 9% | 10% | 20% | 0% |  |
| OPUSDT | 8% | 10% | 23% | 0% |  |
| 1000PEPEUSDT | 8% | 10% | 21% | 0% |  |
| TIAUSDT | 8% | 9% | 20% | 0% |  |
| INJUSDT | 8% | 9% | 21% | 0% |  |
| NEARUSDT | 8% | 9% | 21% | 0% |  |
| UNIUSDT | 8% | 10% | 19% | 0% |  |
| ATOMUSDT | 7% | 10% | 21% | 0% |  |
