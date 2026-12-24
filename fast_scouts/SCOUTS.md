# Fast scouts (15-minute candles, 4-hour horizon) — forward record

Updated 2026-12-24 21:01 UTC. Predictions so far: 4241; scored (horizon passed): 4121. Current models trained to 2026-11-03; historical rows may use earlier models. Every prediction is written before its outcome is known. Information only: no bot trades these.


Prospective paper markouts: prospective_fastup_summary.json (separate hashed model cohorts; no real fills).
| Scout | forward AUC | flagged calls | hit rate when flagged | base rate | paper P&L of flags after costs |
|---|---|---|---|---|---|
| UpScout | 0.653 | 80 | 47.5% | 12.3% | +80 bp/trade |
| DownScout | 0.618 | 87 | 33.3% | 17.8% | -55 bp/trade |

Skill is real only if forward AUC stays above 0.55 and flagged hit rates stay above the base rate over hundreds of scored calls (history: UpScout AUC 0.61, DownScout 0.57 in 2025–26).

## Latest call (2026-12-24T20:45 UTC)

| coin | P(up move 4h) | P(down move 4h) | P(trend turns up) | P(trend turns down) | flags |
|---|---|---|---|---|---|
| XLMUSDT | 18% | 14% | 26% | 0% |  |
| BTCUSDT | 15% | 12% | 27% | 0% |  |
| BNBUSDT | 15% | 11% | 28% | 0% |  |
| XRPUSDT | 14% | 11% | 25% | 0% |  |
| AAVEUSDT | 14% | 11% | 26% | 0% |  |
| ADAUSDT | 13% | 10% | 25% | 0% |  |
| FILUSDT | 13% | 10% | 30% | 0% |  |
| DOTUSDT | 13% | 9% | 29% | 0% |  |
| AVAXUSDT | 13% | 11% | 24% | 0% |  |
| LTCUSDT | 13% | 11% | 28% | 0% |  |
| HBARUSDT | 12% | 10% | 24% | 0% |  |
| SOLUSDT | 12% | 10% | 24% | 0% |  |
| SUIUSDT | 12% | 10% | 24% | 0% |  |
| ETHUSDT | 12% | 10% | 26% | 0% |  |
| TRXUSDT | 12% | 9% | 24% | 0% |  |
| NEARUSDT | 11% | 10% | 25% | 0% |  |
| TIAUSDT | 11% | 10% | 25% | 0% |  |
| LINKUSDT | 11% | 10% | 23% | 0% |  |
| ETCUSDT | 11% | 10% | 25% | 0% |  |
| 1000PEPEUSDT | 11% | 10% | 22% | 0% |  |
| APTUSDT | 10% | 9% | 23% | 0% |  |
| UNIUSDT | 10% | 10% | 23% | 0% |  |
| ARBUSDT | 10% | 9% | 24% | 0% |  |
| BCHUSDT | 10% | 10% | 23% | 0% |  |
| WIFUSDT | 10% | 9% | 22% | 0% |  |
| SEIUSDT | 10% | 10% | 23% | 0% |  |
| DOGEUSDT | 10% | 10% | 22% | 0% |  |
| OPUSDT | 10% | 9% | 21% | 0% |  |
| INJUSDT | 9% | 8% | 22% | 0% |  |
| ATOMUSDT | 8% | 9% | 20% | 0% |  |
