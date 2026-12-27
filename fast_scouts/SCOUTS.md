# Fast scouts (15-minute candles, 4-hour horizon) — forward record

Updated 2026-12-27 14:01 UTC. Predictions so far: 6521; scored (horizon passed): 6401. Current models trained to 2026-11-03; historical rows may use earlier models. Every prediction is written before its outcome is known. Information only: no bot trades these.


Prospective paper markouts: prospective_fastup_summary.json (separate hashed model cohorts; no real fills).
| Scout | forward AUC | flagged calls | hit rate when flagged | base rate | paper P&L of flags after costs |
|---|---|---|---|---|---|
| UpScout | 0.614 | 82 | 46.3% | 11.1% | +73 bp/trade |
| DownScout | 0.671 | 87 | 33.3% | 15.2% | -55 bp/trade |

Skill is real only if forward AUC stays above 0.55 and flagged hit rates stay above the base rate over hundreds of scored calls (history: UpScout AUC 0.61, DownScout 0.57 in 2025–26).

## Latest call (2026-12-27T13:45 UTC)

| coin | P(up move 4h) | P(down move 4h) | P(trend turns up) | P(trend turns down) | flags |
|---|---|---|---|---|---|
| TRXUSDT | 22% | 19% | 0% | 28% |  |
| ETHUSDT | 19% | 19% | 30% | 0% |  |
| HBARUSDT | 18% | 18% | 0% | 30% |  |
| DOGEUSDT | 18% | 21% | 30% | 0% |  |
| BTCUSDT | 18% | 18% | 32% | 0% |  |
| OPUSDT | 17% | 19% | 0% | 27% |  |
| LINKUSDT | 17% | 18% | 30% | 0% |  |
| LTCUSDT | 17% | 19% | 0% | 31% |  |
| BNBUSDT | 17% | 17% | 31% | 0% |  |
| ATOMUSDT | 17% | 18% | 34% | 0% |  |
| SOLUSDT | 16% | 18% | 30% | 0% |  |
| SUIUSDT | 16% | 18% | 29% | 0% |  |
| 1000PEPEUSDT | 16% | 19% | 29% | 0% |  |
| XRPUSDT | 16% | 20% | 29% | 0% |  |
| AVAXUSDT | 16% | 17% | 28% | 0% |  |
| ETCUSDT | 16% | 17% | 0% | 31% |  |
| AAVEUSDT | 16% | 18% | 28% | 0% |  |
| ADAUSDT | 16% | 21% | 29% | 0% |  |
| SEIUSDT | 16% | 18% | 0% | 28% |  |
| BCHUSDT | 15% | 17% | 30% | 0% |  |
| WIFUSDT | 15% | 17% | 0% | 30% |  |
| XLMUSDT | 15% | 21% | 30% | 0% |  |
| FILUSDT | 15% | 18% | 27% | 0% |  |
| DOTUSDT | 14% | 19% | 29% | 0% |  |
| APTUSDT | 14% | 17% | 29% | 0% |  |
| ARBUSDT | 14% | 20% | 28% | 0% |  |
| NEARUSDT | 14% | 20% | 28% | 0% |  |
| TIAUSDT | 14% | 17% | 28% | 0% |  |
| UNIUSDT | 14% | 18% | 28% | 0% |  |
| INJUSDT | 13% | 18% | 28% | 0% |  |
