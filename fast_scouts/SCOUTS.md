# Fast scouts (15-minute candles, 4-hour horizon) — forward record

Updated 2026-12-26 10:08 UTC. Predictions so far: 5561; scored (horizon passed): 5411. Current models trained to 2026-11-03; historical rows may use earlier models. Every prediction is written before its outcome is known. Information only: no bot trades these.


Prospective paper markouts: prospective_fastup_summary.json (separate hashed model cohorts; no real fills).
| Scout | forward AUC | flagged calls | hit rate when flagged | base rate | paper P&L of flags after costs |
|---|---|---|---|---|---|
| UpScout | 0.618 | 82 | 46.3% | 11.9% | +73 bp/trade |
| DownScout | 0.645 | 87 | 33.3% | 17.4% | -55 bp/trade |

Skill is real only if forward AUC stays above 0.55 and flagged hit rates stay above the base rate over hundreds of scored calls (history: UpScout AUC 0.61, DownScout 0.57 in 2025–26).

## Latest call (2026-12-26T09:45 UTC)

| coin | P(up move 4h) | P(down move 4h) | P(trend turns up) | P(trend turns down) | flags |
|---|---|---|---|---|---|
| TRXUSDT | 14% | 9% | 25% | 0% |  |
| INJUSDT | 12% | 11% | 0% | 24% |  |
| DOTUSDT | 10% | 12% | 25% | 0% |  |
| AVAXUSDT | 10% | 14% | 27% | 0% |  |
| BCHUSDT | 9% | 9% | 0% | 22% |  |
| AAVEUSDT | 8% | 8% | 0% | 22% |  |
| NEARUSDT | 7% | 8% | 23% | 0% |  |
| ATOMUSDT | 7% | 10% | 23% | 0% |  |
| APTUSDT | 7% | 11% | 21% | 0% |  |
| BNBUSDT | 7% | 8% | 0% | 21% |  |
| ARBUSDT | 6% | 8% | 21% | 0% |  |
| LTCUSDT | 6% | 7% | 0% | 20% |  |
| TIAUSDT | 6% | 8% | 19% | 0% |  |
| OPUSDT | 6% | 11% | 22% | 0% |  |
| ETHUSDT | 6% | 7% | 0% | 22% |  |
| WIFUSDT | 6% | 9% | 20% | 0% |  |
| LINKUSDT | 5% | 8% | 0% | 23% |  |
| SOLUSDT | 5% | 9% | 0% | 22% |  |
| HBARUSDT | 5% | 9% | 20% | 0% |  |
| SUIUSDT | 5% | 7% | 17% | 0% |  |
| XRPUSDT | 5% | 8% | 0% | 24% |  |
| BTCUSDT | 5% | 8% | 0% | 22% |  |
| UNIUSDT | 5% | 7% | 0% | 18% |  |
| ADAUSDT | 5% | 10% | 19% | 0% |  |
| FILUSDT | 5% | 9% | 15% | 0% |  |
| DOGEUSDT | 4% | 9% | 19% | 0% |  |
| ETCUSDT | 4% | 8% | 17% | 0% |  |
| SEIUSDT | 4% | 7% | 17% | 0% |  |
| XLMUSDT | 4% | 6% | 13% | 0% |  |
| 1000PEPEUSDT | 3% | 4% | 0% | 15% |  |
