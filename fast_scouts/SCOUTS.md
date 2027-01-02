# Fast scouts (15-minute candles, 4-hour horizon) — forward record

Updated 2027-01-02 03:01 UTC. Predictions so far: 11051; scored (horizon passed): 10871. Current models trained to 2026-11-03; historical rows may use earlier models. Every prediction is written before its outcome is known. Information only: no bot trades these.


Prospective paper markouts: prospective_fastup_summary.json (separate hashed model cohorts; no real fills).
| Scout | forward AUC | flagged calls | hit rate when flagged | base rate | paper P&L of flags after costs |
|---|---|---|---|---|---|
| UpScout | 0.567 | 215 | 19.5% | 11.8% | -38 bp/trade |
| DownScout | 0.673 | 123 | 41.5% | 17.3% | -15 bp/trade |

Skill is real only if forward AUC stays above 0.55 and flagged hit rates stay above the base rate over hundreds of scored calls (history: UpScout AUC 0.61, DownScout 0.57 in 2025–26).

## What it said, and what came

| Scout | it said | it came | scored |
|---|---|---|---|
| UpScout | up to 10% | 8.9% | 4295 |
| UpScout | 10% to 20% | 13.3% | 6007 |
| UpScout | 20% to 30% | 18.4% | 499 |
| DownScout | up to 10% | 9.9% | 4351 |
| DownScout | 10% to 20% | 19.9% | 5698 |
| DownScout | 20% to 30% | 39.0% | 792 |

## Latest call (2027-01-02T02:45 UTC)

| coin | says up move 4h | says down move 4h | says trend turns up | says trend turns down | flags |
|---|---|---|---|---|---|
| BCHUSDT | 10% | 8% | 30% | 0% |  |
| LTCUSDT | 9% | 8% | 28% | 0% |  |
| INJUSDT | 9% | 7% | 30% | 0% |  |
| OPUSDT | 9% | 8% | 27% | 0% |  |
| UNIUSDT | 9% | 6% | 31% | 0% |  |
| TRXUSDT | 9% | 11% | 26% | 0% |  |
| ARBUSDT | 9% | 8% | 26% | 0% |  |
| NEARUSDT | 9% | 8% | 27% | 0% |  |
| WIFUSDT | 9% | 7% | 29% | 0% |  |
| BNBUSDT | 7% | 6% | 25% | 0% |  |
| DOGEUSDT | 7% | 6% | 0% | 19% |  |
| BTCUSDT | 7% | 6% | 24% | 0% |  |
| XRPUSDT | 7% | 7% | 26% | 0% |  |
| SOLUSDT | 7% | 6% | 25% | 0% |  |
| SUIUSDT | 6% | 5% | 26% | 0% |  |
| SEIUSDT | 6% | 5% | 26% | 0% |  |
| AVAXUSDT | 6% | 7% | 25% | 0% |  |
| ETCUSDT | 6% | 6% | 25% | 0% |  |
| APTUSDT | 6% | 6% | 24% | 0% |  |
| DOTUSDT | 6% | 6% | 25% | 0% |  |
| 1000PEPEUSDT | 6% | 6% | 26% | 0% |  |
| ETHUSDT | 6% | 6% | 25% | 0% |  |
| XLMUSDT | 6% | 6% | 22% | 0% |  |
| AAVEUSDT | 6% | 5% | 26% | 0% |  |
| FILUSDT | 6% | 6% | 0% | 19% |  |
| ATOMUSDT | 6% | 6% | 22% | 0% |  |
| LINKUSDT | 5% | 5% | 22% | 0% |  |
| TIAUSDT | 5% | 6% | 23% | 0% |  |
| HBARUSDT | 5% | 6% | 23% | 0% |  |
| ADAUSDT | 5% | 6% | 24% | 0% |  |
