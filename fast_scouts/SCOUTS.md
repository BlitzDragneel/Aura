# Fast scouts (15-minute candles, 4-hour horizon) — forward record

Updated 2026-12-24 22:01 UTC. Predictions so far: 4301; scored (horizon passed): 4121. Current models trained to 2026-11-03; historical rows may use earlier models. Every prediction is written before its outcome is known. Information only: no bot trades these.


Prospective paper markouts: prospective_fastup_summary.json (separate hashed model cohorts; no real fills).
| Scout | forward AUC | flagged calls | hit rate when flagged | base rate | paper P&L of flags after costs |
|---|---|---|---|---|---|
| UpScout | 0.653 | 80 | 47.5% | 12.3% | +80 bp/trade |
| DownScout | 0.618 | 87 | 33.3% | 17.8% | -55 bp/trade |

Skill is real only if forward AUC stays above 0.55 and flagged hit rates stay above the base rate over hundreds of scored calls (history: UpScout AUC 0.61, DownScout 0.57 in 2025–26).

## Latest call (2026-12-24T21:45 UTC)

| coin | P(up move 4h) | P(down move 4h) | P(trend turns up) | P(trend turns down) | flags |
|---|---|---|---|---|---|
| ARBUSDT | 12% | 11% | 21% | 0% |  |
| BNBUSDT | 11% | 12% | 23% | 0% |  |
| ETCUSDT | 11% | 11% | 22% | 0% |  |
| DOTUSDT | 11% | 10% | 25% | 0% |  |
| LTCUSDT | 11% | 12% | 0% | 23% |  |
| XLMUSDT | 11% | 11% | 25% | 0% |  |
| WIFUSDT | 10% | 10% | 20% | 0% |  |
| HBARUSDT | 10% | 10% | 21% | 0% |  |
| SEIUSDT | 10% | 10% | 21% | 0% |  |
| BTCUSDT | 10% | 11% | 22% | 0% |  |
| XRPUSDT | 10% | 11% | 22% | 0% |  |
| APTUSDT | 10% | 10% | 21% | 0% |  |
| AAVEUSDT | 10% | 10% | 20% | 0% |  |
| FILUSDT | 9% | 10% | 20% | 0% |  |
| TRXUSDT | 9% | 13% | 22% | 0% |  |
| SUIUSDT | 9% | 10% | 19% | 0% |  |
| BCHUSDT | 9% | 11% | 20% | 0% |  |
| LINKUSDT | 9% | 10% | 19% | 0% |  |
| ATOMUSDT | 9% | 11% | 20% | 0% |  |
| NEARUSDT | 8% | 9% | 19% | 0% |  |
| ETHUSDT | 8% | 10% | 19% | 0% |  |
| ADAUSDT | 8% | 10% | 18% | 0% |  |
| SOLUSDT | 8% | 11% | 20% | 0% |  |
| AVAXUSDT | 8% | 10% | 19% | 0% |  |
| UNIUSDT | 8% | 11% | 19% | 0% |  |
| DOGEUSDT | 8% | 11% | 19% | 0% |  |
| TIAUSDT | 8% | 9% | 18% | 0% |  |
| OPUSDT | 7% | 10% | 22% | 0% |  |
| 1000PEPEUSDT | 7% | 10% | 21% | 0% |  |
| INJUSDT | 7% | 9% | 18% | 0% |  |
