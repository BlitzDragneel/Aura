# Fast scouts (15-minute candles, 4-hour horizon) — forward record

Updated 2027-01-02 02:01 UTC. Predictions so far: 11021; scored (horizon passed): 10841. Current models trained to 2026-11-03; historical rows may use earlier models. Every prediction is written before its outcome is known. Information only: no bot trades these.


Prospective paper markouts: prospective_fastup_summary.json (separate hashed model cohorts; no real fills).
| Scout | forward AUC | flagged calls | hit rate when flagged | base rate | paper P&L of flags after costs |
|---|---|---|---|---|---|
| UpScout | 0.567 | 215 | 19.5% | 11.8% | -38 bp/trade |
| DownScout | 0.673 | 123 | 41.5% | 17.1% | -15 bp/trade |

Skill is real only if forward AUC stays above 0.55 and flagged hit rates stay above the base rate over hundreds of scored calls (history: UpScout AUC 0.61, DownScout 0.57 in 2025–26).

## What it said, and what came

| Scout | it said | it came | scored |
|---|---|---|---|
| UpScout | up to 10% | 8.9% | 4293 |
| UpScout | 10% to 20% | 13.3% | 5979 |
| UpScout | 20% to 30% | 18.4% | 499 |
| DownScout | up to 10% | 9.9% | 4351 |
| DownScout | 10% to 20% | 19.7% | 5668 |
| DownScout | 20% to 30% | 39.0% | 792 |

## Latest call (2027-01-02T01:45 UTC)

| coin | says up move 4h | says down move 4h | says trend turns up | says trend turns down | flags |
|---|---|---|---|---|---|
| 1000PEPEUSDT | 10% | 7% | 28% | 0% |  |
| TRXUSDT | 9% | 9% | 28% | 0% |  |
| ETCUSDT | 9% | 10% | 25% | 0% |  |
| XRPUSDT | 8% | 8% | 26% | 0% |  |
| DOTUSDT | 8% | 8% | 26% | 0% |  |
| APTUSDT | 8% | 7% | 25% | 0% |  |
| BTCUSDT | 8% | 6% | 26% | 0% |  |
| FILUSDT | 7% | 8% | 26% | 0% |  |
| BNBUSDT | 7% | 7% | 27% | 0% |  |
| LTCUSDT | 7% | 6% | 26% | 0% |  |
| ATOMUSDT | 7% | 6% | 25% | 0% |  |
| OPUSDT | 7% | 6% | 25% | 0% |  |
| BCHUSDT | 7% | 6% | 29% | 0% |  |
| NEARUSDT | 7% | 8% | 21% | 0% |  |
| XLMUSDT | 7% | 6% | 26% | 0% |  |
| ETHUSDT | 7% | 7% | 26% | 0% |  |
| DOGEUSDT | 6% | 6% | 23% | 0% |  |
| AVAXUSDT | 6% | 6% | 24% | 0% |  |
| SEIUSDT | 6% | 5% | 26% | 0% |  |
| UNIUSDT | 6% | 5% | 26% | 0% |  |
| LINKUSDT | 6% | 6% | 24% | 0% |  |
| INJUSDT | 6% | 6% | 23% | 0% |  |
| SOLUSDT | 6% | 6% | 24% | 0% |  |
| ARBUSDT | 6% | 5% | 23% | 0% |  |
| ADAUSDT | 6% | 5% | 26% | 0% |  |
| WIFUSDT | 6% | 6% | 23% | 0% |  |
| AAVEUSDT | 6% | 5% | 23% | 0% |  |
| HBARUSDT | 6% | 5% | 24% | 0% |  |
| SUIUSDT | 5% | 5% | 24% | 0% |  |
| TIAUSDT | 5% | 6% | 23% | 0% |  |
