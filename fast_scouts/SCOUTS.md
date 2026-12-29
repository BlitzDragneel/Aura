# Fast scouts (15-minute candles, 4-hour horizon) — forward record

Updated 2026-12-29 19:01 UTC. Predictions so far: 8351; scored (horizon passed): 8171. Current models trained to 2026-11-03; historical rows may use earlier models. Every prediction is written before its outcome is known. Information only: no bot trades these.


Prospective paper markouts: prospective_fastup_summary.json (separate hashed model cohorts; no real fills).
| Scout | forward AUC | flagged calls | hit rate when flagged | base rate | paper P&L of flags after costs |
|---|---|---|---|---|---|
| UpScout | 0.571 | 208 | 19.7% | 10.6% | -38 bp/trade |
| DownScout | 0.664 | 117 | 42.7% | 16.9% | -15 bp/trade |

Skill is real only if forward AUC stays above 0.55 and flagged hit rates stay above the base rate over hundreds of scored calls (history: UpScout AUC 0.61, DownScout 0.57 in 2025–26).

## What it said, and what came

| Scout | it said | it came | scored |
|---|---|---|---|
| UpScout | up to 10% | 8.0% | 3430 |
| UpScout | 10% to 20% | 11.8% | 4238 |
| UpScout | 20% to 30% | 18.9% | 434 |
| DownScout | up to 10% | 10.3% | 3285 |
| DownScout | 10% to 20% | 18.3% | 4165 |
| DownScout | 20% to 30% | 39.8% | 691 |

## Latest call (2026-12-29T18:45 UTC)

| coin | says up move 4h | says down move 4h | says trend turns up | says trend turns down | flags |
|---|---|---|---|---|---|
| WIFUSDT | 21% | 18% | 0% | 31% |  |
| LTCUSDT | 16% | 16% | 30% | 0% |  |
| XRPUSDT | 15% | 11% | 30% | 0% |  |
| TRXUSDT | 15% | 10% | 24% | 0% |  |
| NEARUSDT | 15% | 13% | 0% | 28% |  |
| LINKUSDT | 15% | 12% | 31% | 0% |  |
| OPUSDT | 14% | 12% | 29% | 0% |  |
| AAVEUSDT | 14% | 12% | 30% | 0% |  |
| ADAUSDT | 13% | 11% | 28% | 0% |  |
| ARBUSDT | 13% | 11% | 30% | 0% |  |
| ATOMUSDT | 13% | 11% | 0% | 22% |  |
| SOLUSDT | 13% | 11% | 27% | 0% |  |
| DOGEUSDT | 13% | 12% | 28% | 0% |  |
| 1000PEPEUSDT | 13% | 10% | 27% | 0% |  |
| FILUSDT | 13% | 10% | 31% | 0% |  |
| AVAXUSDT | 13% | 11% | 29% | 0% |  |
| TIAUSDT | 12% | 11% | 26% | 0% |  |
| APTUSDT | 12% | 11% | 28% | 0% |  |
| BCHUSDT | 12% | 11% | 28% | 0% |  |
| DOTUSDT | 12% | 11% | 0% | 23% |  |
| SEIUSDT | 12% | 11% | 28% | 0% |  |
| ETCUSDT | 12% | 11% | 29% | 0% |  |
| BTCUSDT | 12% | 10% | 28% | 0% |  |
| INJUSDT | 12% | 11% | 27% | 0% |  |
| HBARUSDT | 12% | 10% | 26% | 0% |  |
| XLMUSDT | 11% | 11% | 0% | 22% |  |
| BNBUSDT | 11% | 11% | 29% | 0% |  |
| SUIUSDT | 11% | 11% | 26% | 0% |  |
| UNIUSDT | 11% | 10% | 25% | 0% |  |
| ETHUSDT | 11% | 10% | 27% | 0% |  |
