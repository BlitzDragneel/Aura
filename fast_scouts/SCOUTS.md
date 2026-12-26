# Fast scouts (15-minute candles, 4-hour horizon) — forward record

Updated 2026-12-26 00:01 UTC. Predictions so far: 5201; scored (horizon passed): 5051. Current models trained to 2026-11-03; historical rows may use earlier models. Every prediction is written before its outcome is known. Information only: no bot trades these.


Prospective paper markouts: prospective_fastup_summary.json (separate hashed model cohorts; no real fills).
| Scout | forward AUC | flagged calls | hit rate when flagged | base rate | paper P&L of flags after costs |
|---|---|---|---|---|---|
| UpScout | 0.614 | 82 | 46.3% | 12.4% | +73 bp/trade |
| DownScout | 0.669 | 87 | 33.3% | 16.6% | -55 bp/trade |

Skill is real only if forward AUC stays above 0.55 and flagged hit rates stay above the base rate over hundreds of scored calls (history: UpScout AUC 0.61, DownScout 0.57 in 2025–26).

## Latest call (2026-12-25T23:45 UTC)

| coin | P(up move 4h) | P(down move 4h) | P(trend turns up) | P(trend turns down) | flags |
|---|---|---|---|---|---|
| TIAUSDT | 16% | 11% | 0% | 28% |  |
| FILUSDT | 13% | 9% | 0% | 21% |  |
| BTCUSDT | 11% | 8% | 0% | 25% |  |
| ETHUSDT | 11% | 8% | 0% | 23% |  |
| ATOMUSDT | 10% | 9% | 0% | 21% |  |
| TRXUSDT | 10% | 8% | 27% | 0% |  |
| LINKUSDT | 10% | 8% | 0% | 22% |  |
| BCHUSDT | 10% | 8% | 0% | 23% |  |
| ETCUSDT | 10% | 9% | 0% | 21% |  |
| LTCUSDT | 10% | 9% | 0% | 20% |  |
| BNBUSDT | 10% | 8% | 0% | 22% |  |
| ARBUSDT | 10% | 8% | 0% | 23% |  |
| DOGEUSDT | 10% | 9% | 0% | 21% |  |
| DOTUSDT | 10% | 9% | 0% | 21% |  |
| AVAXUSDT | 10% | 9% | 0% | 21% |  |
| 1000PEPEUSDT | 10% | 8% | 0% | 19% |  |
| APTUSDT | 10% | 9% | 0% | 22% |  |
| SUIUSDT | 10% | 9% | 0% | 22% |  |
| XLMUSDT | 10% | 9% | 0% | 22% |  |
| SEIUSDT | 10% | 8% | 0% | 22% |  |
| OPUSDT | 10% | 8% | 0% | 23% |  |
| ADAUSDT | 9% | 9% | 0% | 22% |  |
| WIFUSDT | 9% | 8% | 0% | 21% |  |
| SOLUSDT | 9% | 8% | 0% | 21% |  |
| NEARUSDT | 9% | 8% | 0% | 22% |  |
| AAVEUSDT | 9% | 8% | 0% | 22% |  |
| HBARUSDT | 9% | 8% | 0% | 21% |  |
| XRPUSDT | 9% | 8% | 0% | 22% |  |
| UNIUSDT | 9% | 9% | 0% | 23% |  |
| INJUSDT | 9% | 7% | 0% | 22% |  |
