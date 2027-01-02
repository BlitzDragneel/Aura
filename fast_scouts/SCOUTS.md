# Fast scouts (15-minute candles, 4-hour horizon) — forward record

Updated 2027-01-02 05:01 UTC. Predictions so far: 11141; scored (horizon passed): 10961. Current models trained to 2026-11-03; historical rows may use earlier models. Every prediction is written before its outcome is known. Information only: no bot trades these.


Prospective paper markouts: prospective_fastup_summary.json (separate hashed model cohorts; no real fills).
| Scout | forward AUC | flagged calls | hit rate when flagged | base rate | paper P&L of flags after costs |
|---|---|---|---|---|---|
| UpScout | 0.568 | 215 | 19.5% | 11.7% | -38 bp/trade |
| DownScout | 0.672 | 123 | 41.5% | 17.3% | -15 bp/trade |

Skill is real only if forward AUC stays above 0.55 and flagged hit rates stay above the base rate over hundreds of scored calls (history: UpScout AUC 0.61, DownScout 0.57 in 2025–26).

## What it said, and what came

| Scout | it said | it came | scored |
|---|---|---|---|
| UpScout | up to 10% | 8.8% | 4336 |
| UpScout | 10% to 20% | 13.1% | 6056 |
| UpScout | 20% to 30% | 18.4% | 499 |
| DownScout | up to 10% | 9.9% | 4381 |
| DownScout | 10% to 20% | 20.0% | 5758 |
| DownScout | 20% to 30% | 39.0% | 792 |

## Latest call (2027-01-02T04:45 UTC)

| coin | says up move 4h | says down move 4h | says trend turns up | says trend turns down | flags |
|---|---|---|---|---|---|
| TRXUSDT | 9% | 16% | 29% | 0% |  |
| NEARUSDT | 8% | 12% | 25% | 0% |  |
| ETHUSDT | 8% | 11% | 28% | 0% |  |
| BTCUSDT | 7% | 9% | 0% | 26% |  |
| BCHUSDT | 7% | 8% | 28% | 0% |  |
| UNIUSDT | 6% | 9% | 23% | 0% |  |
| ARBUSDT | 6% | 10% | 23% | 0% |  |
| OPUSDT | 6% | 8% | 24% | 0% |  |
| FILUSDT | 6% | 8% | 0% | 21% |  |
| INJUSDT | 6% | 10% | 22% | 0% |  |
| SUIUSDT | 6% | 8% | 21% | 0% |  |
| BNBUSDT | 6% | 9% | 0% | 27% |  |
| TIAUSDT | 5% | 9% | 0% | 22% |  |
| XRPUSDT | 5% | 8% | 0% | 24% |  |
| DOTUSDT | 5% | 9% | 19% | 0% |  |
| LINKUSDT | 5% | 9% | 22% | 0% |  |
| AVAXUSDT | 5% | 8% | 20% | 0% |  |
| WIFUSDT | 5% | 6% | 21% | 0% |  |
| LTCUSDT | 5% | 8% | 20% | 0% |  |
| ATOMUSDT | 5% | 8% | 17% | 0% |  |
| HBARUSDT | 5% | 9% | 22% | 0% |  |
| 1000PEPEUSDT | 5% | 9% | 0% | 32% |  |
| ADAUSDT | 4% | 8% | 19% | 18% |  |
| SOLUSDT | 4% | 9% | 0% | 20% |  |
| APTUSDT | 4% | 7% | 0% | 22% |  |
| ETCUSDT | 4% | 7% | 0% | 21% |  |
| DOGEUSDT | 4% | 7% | 0% | 21% |  |
| SEIUSDT | 4% | 6% | 19% | 0% |  |
| AAVEUSDT | 4% | 8% | 19% | 0% |  |
| XLMUSDT | 3% | 8% | 0% | 21% |  |
