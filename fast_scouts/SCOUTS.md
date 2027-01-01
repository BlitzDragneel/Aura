# Fast scouts (15-minute candles, 4-hour horizon) — forward record

Updated 2027-01-01 21:01 UTC. Predictions so far: 10841; scored (horizon passed): 10691. Current models trained to 2026-11-03; historical rows may use earlier models. Every prediction is written before its outcome is known. Information only: no bot trades these.


Prospective paper markouts: prospective_fastup_summary.json (separate hashed model cohorts; no real fills).
| Scout | forward AUC | flagged calls | hit rate when flagged | base rate | paper P&L of flags after costs |
|---|---|---|---|---|---|
| UpScout | 0.568 | 215 | 19.5% | 12.0% | -38 bp/trade |
| DownScout | 0.684 | 123 | 41.5% | 16.0% | -15 bp/trade |

Skill is real only if forward AUC stays above 0.55 and flagged hit rates stay above the base rate over hundreds of scored calls (history: UpScout AUC 0.61, DownScout 0.57 in 2025–26).

## What it said, and what came

| Scout | it said | it came | scored |
|---|---|---|---|
| UpScout | up to 10% | 9.0% | 4250 |
| UpScout | 10% to 20% | 13.6% | 5872 |
| UpScout | 20% to 30% | 18.4% | 499 |
| DownScout | up to 10% | 8.9% | 4300 |
| DownScout | 10% to 20% | 18.3% | 5569 |
| DownScout | 20% to 30% | 39.0% | 792 |

## Latest call (2027-01-01T20:45 UTC)

| coin | says up move 4h | says down move 4h | says trend turns up | says trend turns down | flags |
|---|---|---|---|---|---|
| NEARUSDT | 14% | 12% | 32% | 0% |  |
| APTUSDT | 14% | 17% | 32% | 0% |  |
| HBARUSDT | 14% | 16% | 33% | 0% |  |
| LINKUSDT | 13% | 15% | 31% | 0% |  |
| WIFUSDT | 13% | 13% | 31% | 0% |  |
| OPUSDT | 13% | 13% | 30% | 0% |  |
| UNIUSDT | 13% | 16% | 31% | 0% |  |
| DOGEUSDT | 12% | 17% | 32% | 0% |  |
| AAVEUSDT | 12% | 13% | 30% | 0% |  |
| XRPUSDT | 11% | 12% | 30% | 0% |  |
| ADAUSDT | 11% | 12% | 31% | 0% |  |
| ETCUSDT | 11% | 12% | 29% | 0% |  |
| ETHUSDT | 11% | 13% | 29% | 0% |  |
| 1000PEPEUSDT | 11% | 16% | 28% | 0% |  |
| AVAXUSDT | 11% | 11% | 31% | 0% |  |
| SOLUSDT | 11% | 13% | 28% | 0% |  |
| LTCUSDT | 11% | 9% | 24% | 0% |  |
| INJUSDT | 10% | 13% | 30% | 0% |  |
| DOTUSDT | 10% | 12% | 27% | 0% |  |
| ARBUSDT | 10% | 14% | 29% | 0% |  |
| TIAUSDT | 10% | 13% | 26% | 0% |  |
| BNBUSDT | 10% | 13% | 27% | 0% |  |
| BTCUSDT | 9% | 13% | 27% | 0% |  |
| BCHUSDT | 9% | 13% | 27% | 0% |  |
| SEIUSDT | 9% | 13% | 27% | 0% |  |
| TRXUSDT | 9% | 10% | 0% | 18% |  |
| XLMUSDT | 9% | 11% | 28% | 0% |  |
| FILUSDT | 9% | 13% | 27% | 0% |  |
| SUIUSDT | 9% | 11% | 28% | 0% |  |
| ATOMUSDT | 8% | 11% | 25% | 0% |  |
