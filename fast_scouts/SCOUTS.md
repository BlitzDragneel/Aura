# Fast scouts (15-minute candles, 4-hour horizon) — forward record

Updated 2026-12-25 14:01 UTC. Predictions so far: 4841; scored (horizon passed): 4721. Current models trained to 2026-11-03; historical rows may use earlier models. Every prediction is written before its outcome is known. Information only: no bot trades these.


Prospective paper markouts: prospective_fastup_summary.json (separate hashed model cohorts; no real fills).
| Scout | forward AUC | flagged calls | hit rate when flagged | base rate | paper P&L of flags after costs |
|---|---|---|---|---|---|
| UpScout | 0.614 | 82 | 46.3% | 13.1% | +73 bp/trade |
| DownScout | 0.641 | 87 | 33.3% | 15.9% | -55 bp/trade |

Skill is real only if forward AUC stays above 0.55 and flagged hit rates stay above the base rate over hundreds of scored calls (history: UpScout AUC 0.61, DownScout 0.57 in 2025–26).

## Latest call (2026-12-25T13:45 UTC)

| coin | P(up move 4h) | P(down move 4h) | P(trend turns up) | P(trend turns down) | flags |
|---|---|---|---|---|---|
| TRXUSDT | 17% | 19% | 29% | 0% |  |
| 1000PEPEUSDT | 16% | 22% | 25% | 0% |  |
| BNBUSDT | 16% | 21% | 26% | 0% |  |
| BTCUSDT | 15% | 20% | 26% | 0% |  |
| ETHUSDT | 15% | 19% | 26% | 0% |  |
| SUIUSDT | 15% | 19% | 26% | 0% |  |
| BCHUSDT | 15% | 21% | 27% | 0% |  |
| DOTUSDT | 14% | 21% | 27% | 0% |  |
| XRPUSDT | 14% | 20% | 25% | 0% |  |
| SOLUSDT | 14% | 19% | 27% | 0% |  |
| DOGEUSDT | 14% | 21% | 26% | 0% |  |
| ETCUSDT | 14% | 20% | 27% | 0% |  |
| ATOMUSDT | 14% | 20% | 27% | 0% |  |
| WIFUSDT | 14% | 20% | 26% | 0% |  |
| AAVEUSDT | 14% | 19% | 26% | 0% |  |
| FILUSDT | 14% | 20% | 28% | 0% |  |
| APTUSDT | 14% | 20% | 26% | 0% |  |
| ADAUSDT | 14% | 20% | 26% | 0% |  |
| XLMUSDT | 13% | 19% | 27% | 0% |  |
| LINKUSDT | 13% | 21% | 24% | 0% |  |
| INJUSDT | 13% | 19% | 23% | 0% |  |
| LTCUSDT | 13% | 20% | 24% | 0% |  |
| NEARUSDT | 13% | 19% | 27% | 0% |  |
| AVAXUSDT | 13% | 19% | 25% | 0% |  |
| UNIUSDT | 13% | 20% | 26% | 0% |  |
| TIAUSDT | 13% | 19% | 24% | 0% |  |
| OPUSDT | 13% | 19% | 24% | 0% |  |
| SEIUSDT | 13% | 19% | 25% | 0% |  |
| HBARUSDT | 12% | 17% | 25% | 0% |  |
| ARBUSDT | 11% | 19% | 26% | 0% |  |
