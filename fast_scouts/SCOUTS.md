# Fast scouts (15-minute candles, 4-hour horizon) — forward record

Updated 2027-01-02 10:01 UTC. Predictions so far: 11291; scored (horizon passed): 11141. Current models trained to 2026-11-03; historical rows may use earlier models. Every prediction is written before its outcome is known. Information only: no bot trades these.


Prospective paper markouts: prospective_fastup_summary.json (separate hashed model cohorts; no real fills).
| Scout | forward AUC | flagged calls | hit rate when flagged | base rate | paper P&L of flags after costs |
|---|---|---|---|---|---|
| UpScout | 0.574 | 215 | 19.5% | 11.5% | -38 bp/trade |
| DownScout | 0.664 | 123 | 41.5% | 17.5% | -15 bp/trade |

Skill is real only if forward AUC stays above 0.55 and flagged hit rates stay above the base rate over hundreds of scored calls (history: UpScout AUC 0.61, DownScout 0.57 in 2025–26).

## What it said, and what came

| Scout | it said | it came | scored |
|---|---|---|---|
| UpScout | up to 10% | 8.5% | 4512 |
| UpScout | 10% to 20% | 13.1% | 6060 |
| UpScout | 20% to 30% | 18.4% | 499 |
| DownScout | up to 10% | 10.5% | 4529 |
| DownScout | 10% to 20% | 20.0% | 5790 |
| DownScout | 20% to 30% | 39.0% | 792 |

## Latest call (2027-01-02T09:45 UTC)

| coin | says up move 4h | says down move 4h | says trend turns up | says trend turns down | flags |
|---|---|---|---|---|---|
| ATOMUSDT | 12% | 8% | 0% | 24% |  |
| ADAUSDT | 12% | 9% | 28% | 0% |  |
| ETHUSDT | 11% | 8% | 28% | 0% |  |
| BCHUSDT | 11% | 9% | 0% | 25% |  |
| AVAXUSDT | 11% | 10% | 28% | 0% |  |
| 1000PEPEUSDT | 10% | 10% | 26% | 0% |  |
| UNIUSDT | 10% | 9% | 32% | 0% |  |
| DOGEUSDT | 10% | 7% | 0% | 21% |  |
| SEIUSDT | 10% | 8% | 26% | 0% |  |
| INJUSDT | 9% | 9% | 30% | 0% |  |
| NEARUSDT | 9% | 8% | 27% | 0% |  |
| TRXUSDT | 9% | 12% | 0% | 22% |  |
| OPUSDT | 9% | 8% | 24% | 0% |  |
| APTUSDT | 8% | 8% | 0% | 24% |  |
| XRPUSDT | 8% | 9% | 25% | 0% |  |
| BTCUSDT | 8% | 7% | 0% | 23% |  |
| TIAUSDT | 8% | 8% | 0% | 25% |  |
| WIFUSDT | 8% | 8% | 0% | 26% |  |
| ARBUSDT | 7% | 7% | 0% | 24% |  |
| DOTUSDT | 7% | 8% | 0% | 33% |  |
| AAVEUSDT | 7% | 8% | 0% | 24% |  |
| ETCUSDT | 7% | 8% | 22% | 0% |  |
| SOLUSDT | 7% | 8% | 0% | 28% |  |
| LTCUSDT | 7% | 7% | 23% | 0% |  |
| LINKUSDT | 7% | 8% | 22% | 0% |  |
| SUIUSDT | 7% | 9% | 21% | 0% |  |
| FILUSDT | 7% | 8% | 22% | 0% |  |
| BNBUSDT | 6% | 6% | 0% | 21% |  |
| HBARUSDT | 6% | 8% | 21% | 0% |  |
| XLMUSDT | 5% | 7% | 21% | 0% |  |
