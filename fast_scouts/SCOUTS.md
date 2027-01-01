# Fast scouts (15-minute candles, 4-hour horizon) — forward record

Updated 2027-01-01 19:01 UTC. Predictions so far: 10781; scored (horizon passed): 10631. Current models trained to 2026-11-03; historical rows may use earlier models. Every prediction is written before its outcome is known. Information only: no bot trades these.


Prospective paper markouts: prospective_fastup_summary.json (separate hashed model cohorts; no real fills).
| Scout | forward AUC | flagged calls | hit rate when flagged | base rate | paper P&L of flags after costs |
|---|---|---|---|---|---|
| UpScout | 0.568 | 215 | 19.5% | 12.0% | -38 bp/trade |
| DownScout | 0.684 | 123 | 41.5% | 16.0% | -15 bp/trade |

Skill is real only if forward AUC stays above 0.55 and flagged hit rates stay above the base rate over hundreds of scored calls (history: UpScout AUC 0.61, DownScout 0.57 in 2025–26).

## What it said, and what came

| Scout | it said | it came | scored |
|---|---|---|---|
| UpScout | up to 10% | 9.0% | 4240 |
| UpScout | 10% to 20% | 13.7% | 5823 |
| UpScout | 20% to 30% | 18.5% | 498 |
| DownScout | up to 10% | 8.9% | 4265 |
| DownScout | 10% to 20% | 18.3% | 5545 |
| DownScout | 20% to 30% | 39.1% | 791 |

## Latest call (2027-01-01T18:45 UTC)

| coin | says up move 4h | says down move 4h | says trend turns up | says trend turns down | flags |
|---|---|---|---|---|---|
| TRXUSDT | 19% | 18% | 0% | 20% |  |
| WIFUSDT | 16% | 13% | 32% | 0% |  |
| NEARUSDT | 13% | 11% | 0% | 27% |  |
| AAVEUSDT | 12% | 12% | 0% | 21% |  |
| INJUSDT | 12% | 13% | 0% | 20% |  |
| DOTUSDT | 12% | 11% | 31% | 0% |  |
| LTCUSDT | 11% | 9% | 0% | 19% |  |
| ADAUSDT | 11% | 11% | 30% | 0% |  |
| UNIUSDT | 11% | 12% | 29% | 0% |  |
| ETHUSDT | 11% | 10% | 0% | 17% |  |
| OPUSDT | 11% | 11% | 28% | 0% |  |
| ETCUSDT | 11% | 10% | 0% | 17% |  |
| AVAXUSDT | 11% | 10% | 0% | 16% |  |
| XRPUSDT | 10% | 9% | 0% | 18% |  |
| SUIUSDT | 10% | 10% | 0% | 19% |  |
| SOLUSDT | 10% | 10% | 0% | 20% |  |
| LINKUSDT | 10% | 10% | 0% | 18% |  |
| HBARUSDT | 10% | 10% | 0% | 20% |  |
| APTUSDT | 10% | 11% | 29% | 0% |  |
| ARBUSDT | 10% | 12% | 28% | 0% |  |
| BTCUSDT | 9% | 13% | 0% | 18% |  |
| DOGEUSDT | 9% | 12% | 29% | 0% |  |
| 1000PEPEUSDT | 9% | 14% | 0% | 24% |  |
| BCHUSDT | 9% | 9% | 0% | 17% |  |
| FILUSDT | 9% | 11% | 26% | 0% |  |
| XLMUSDT | 9% | 9% | 0% | 18% |  |
| SEIUSDT | 9% | 11% | 26% | 0% |  |
| TIAUSDT | 9% | 9% | 25% | 0% |  |
| BNBUSDT | 9% | 11% | 0% | 19% |  |
| ATOMUSDT | 8% | 10% | 25% | 0% |  |
