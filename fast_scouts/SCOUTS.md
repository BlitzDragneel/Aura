# Fast scouts (15-minute candles, 4-hour horizon) — forward record

Updated 2026-12-29 20:01 UTC. Predictions so far: 8381; scored (horizon passed): 8201. Current models trained to 2026-11-03; historical rows may use earlier models. Every prediction is written before its outcome is known. Information only: no bot trades these.


Prospective paper markouts: prospective_fastup_summary.json (separate hashed model cohorts; no real fills).
| Scout | forward AUC | flagged calls | hit rate when flagged | base rate | paper P&L of flags after costs |
|---|---|---|---|---|---|
| UpScout | 0.570 | 208 | 19.7% | 10.6% | -38 bp/trade |
| DownScout | 0.664 | 117 | 42.7% | 16.9% | -15 bp/trade |

Skill is real only if forward AUC stays above 0.55 and flagged hit rates stay above the base rate over hundreds of scored calls (history: UpScout AUC 0.61, DownScout 0.57 in 2025–26).

## What it said, and what came

| Scout | it said | it came | scored |
|---|---|---|---|
| UpScout | up to 10% | 8.0% | 3430 |
| UpScout | 10% to 20% | 11.8% | 4268 |
| UpScout | 20% to 30% | 18.9% | 434 |
| DownScout | up to 10% | 10.3% | 3285 |
| DownScout | 10% to 20% | 18.3% | 4195 |
| DownScout | 20% to 30% | 39.8% | 691 |

## Latest call (2026-12-29T19:45 UTC)

| coin | says up move 4h | says down move 4h | says trend turns up | says trend turns down | flags |
|---|---|---|---|---|---|
| WIFUSDT | 21% | 17% | 0% | 30% |  |
| NEARUSDT | 15% | 13% | 0% | 28% |  |
| DOTUSDT | 14% | 12% | 27% | 0% |  |
| TRXUSDT | 13% | 10% | 0% | 22% |  |
| XRPUSDT | 13% | 10% | 28% | 0% |  |
| AAVEUSDT | 12% | 10% | 32% | 0% |  |
| TIAUSDT | 12% | 11% | 29% | 0% |  |
| ATOMUSDT | 12% | 11% | 0% | 26% |  |
| FILUSDT | 12% | 10% | 29% | 0% |  |
| ARBUSDT | 11% | 10% | 30% | 0% |  |
| OPUSDT | 11% | 10% | 27% | 0% |  |
| SOLUSDT | 11% | 10% | 27% | 0% |  |
| APTUSDT | 11% | 10% | 26% | 0% |  |
| SEIUSDT | 11% | 10% | 28% | 0% |  |
| BNBUSDT | 11% | 11% | 29% | 0% |  |
| INJUSDT | 11% | 10% | 28% | 0% |  |
| LTCUSDT | 11% | 10% | 27% | 0% |  |
| LINKUSDT | 11% | 10% | 27% | 0% |  |
| ADAUSDT | 10% | 10% | 27% | 0% |  |
| AVAXUSDT | 10% | 10% | 26% | 0% |  |
| SUIUSDT | 10% | 10% | 26% | 0% |  |
| ETCUSDT | 10% | 10% | 25% | 0% |  |
| BCHUSDT | 10% | 10% | 27% | 0% |  |
| 1000PEPEUSDT | 10% | 10% | 24% | 0% |  |
| ETHUSDT | 10% | 10% | 26% | 0% |  |
| DOGEUSDT | 9% | 10% | 26% | 0% |  |
| XLMUSDT | 9% | 10% | 0% | 22% |  |
| HBARUSDT | 9% | 10% | 26% | 0% |  |
| BTCUSDT | 9% | 10% | 26% | 0% |  |
| UNIUSDT | 8% | 9% | 21% | 0% |  |
