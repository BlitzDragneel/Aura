# Fast scouts (15-minute candles, 4-hour horizon) — forward record

Updated 2026-12-30 02:01 UTC. Predictions so far: 8591; scored (horizon passed): 8411. Current models trained to 2026-11-03; historical rows may use earlier models. Every prediction is written before its outcome is known. Information only: no bot trades these.


Prospective paper markouts: prospective_fastup_summary.json (separate hashed model cohorts; no real fills).
| Scout | forward AUC | flagged calls | hit rate when flagged | base rate | paper P&L of flags after costs |
|---|---|---|---|---|---|
| UpScout | 0.570 | 208 | 19.7% | 10.4% | -38 bp/trade |
| DownScout | 0.663 | 117 | 42.7% | 16.6% | -15 bp/trade |

Skill is real only if forward AUC stays above 0.55 and flagged hit rates stay above the base rate over hundreds of scored calls (history: UpScout AUC 0.61, DownScout 0.57 in 2025–26).

## What it said, and what came

| Scout | it said | it came | scored |
|---|---|---|---|
| UpScout | up to 10% | 8.0% | 3470 |
| UpScout | 10% to 20% | 11.5% | 4435 |
| UpScout | 20% to 30% | 19.2% | 437 |
| DownScout | up to 10% | 10.2% | 3337 |
| DownScout | 10% to 20% | 17.9% | 4353 |
| DownScout | 20% to 30% | 39.8% | 691 |

## Latest call (2026-12-30T01:45 UTC)

| coin | says up move 4h | says down move 4h | says trend turns up | says trend turns down | flags |
|---|---|---|---|---|---|
| TRXUSDT | 18% | 12% | 33% | 0% |  |
| WIFUSDT | 13% | 11% | 31% | 0% |  |
| NEARUSDT | 12% | 11% | 0% | 29% |  |
| ETCUSDT | 11% | 11% | 27% | 0% |  |
| 1000PEPEUSDT | 10% | 9% | 0% | 26% |  |
| INJUSDT | 10% | 11% | 0% | 27% |  |
| DOGEUSDT | 10% | 12% | 0% | 24% |  |
| HBARUSDT | 10% | 12% | 26% | 0% |  |
| LTCUSDT | 10% | 11% | 27% | 0% |  |
| XLMUSDT | 10% | 11% | 0% | 20% |  |
| SEIUSDT | 10% | 10% | 26% | 0% |  |
| AVAXUSDT | 10% | 12% | 30% | 0% |  |
| FILUSDT | 10% | 10% | 0% | 24% |  |
| XRPUSDT | 10% | 12% | 0% | 25% |  |
| SOLUSDT | 10% | 12% | 0% | 29% |  |
| ARBUSDT | 9% | 10% | 25% | 0% |  |
| SUIUSDT | 9% | 12% | 0% | 22% |  |
| ATOMUSDT | 9% | 11% | 25% | 0% |  |
| ADAUSDT | 9% | 11% | 0% | 22% |  |
| BTCUSDT | 9% | 12% | 0% | 28% |  |
| APTUSDT | 9% | 10% | 25% | 0% |  |
| DOTUSDT | 9% | 10% | 0% | 21% |  |
| BNBUSDT | 9% | 12% | 27% | 0% |  |
| TIAUSDT | 9% | 9% | 0% | 27% |  |
| BCHUSDT | 9% | 9% | 27% | 0% |  |
| LINKUSDT | 9% | 10% | 25% | 0% |  |
| OPUSDT | 9% | 9% | 0% | 25% |  |
| ETHUSDT | 8% | 11% | 0% | 28% |  |
| UNIUSDT | 8% | 9% | 0% | 24% |  |
| AAVEUSDT | 8% | 9% | 0% | 27% |  |
