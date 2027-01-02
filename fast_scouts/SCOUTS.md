# Fast scouts (15-minute candles, 4-hour horizon) — forward record

Updated 2027-01-02 11:01 UTC. Predictions so far: 11351; scored (horizon passed): 11171. Current models trained to 2026-11-03; historical rows may use earlier models. Every prediction is written before its outcome is known. Information only: no bot trades these.


Prospective paper markouts: prospective_fastup_summary.json (separate hashed model cohorts; no real fills).
| Scout | forward AUC | flagged calls | hit rate when flagged | base rate | paper P&L of flags after costs |
|---|---|---|---|---|---|
| UpScout | 0.575 | 215 | 19.5% | 11.5% | -38 bp/trade |
| DownScout | 0.665 | 123 | 41.5% | 17.4% | -15 bp/trade |

Skill is real only if forward AUC stays above 0.55 and flagged hit rates stay above the base rate over hundreds of scored calls (history: UpScout AUC 0.61, DownScout 0.57 in 2025–26).

## What it said, and what came

| Scout | it said | it came | scored |
|---|---|---|---|
| UpScout | up to 10% | 8.5% | 4541 |
| UpScout | 10% to 20% | 13.1% | 6061 |
| UpScout | 20% to 30% | 18.4% | 499 |
| DownScout | up to 10% | 10.5% | 4558 |
| DownScout | 10% to 20% | 20.0% | 5791 |
| DownScout | 20% to 30% | 39.0% | 792 |

## Latest call (2027-01-02T10:45 UTC)

| coin | says up move 4h | says down move 4h | says trend turns up | says trend turns down | flags |
|---|---|---|---|---|---|
| ATOMUSDT | 14% | 9% | 0% | 22% |  |
| INJUSDT | 13% | 15% | 26% | 0% |  |
| ARBUSDT | 13% | 11% | 0% | 25% |  |
| 1000PEPEUSDT | 13% | 13% | 0% | 23% |  |
| BTCUSDT | 13% | 10% | 0% | 23% |  |
| AVAXUSDT | 13% | 16% | 27% | 0% |  |
| AAVEUSDT | 12% | 14% | 27% | 0% |  |
| DOGEUSDT | 12% | 10% | 0% | 20% |  |
| BCHUSDT | 12% | 11% | 0% | 23% |  |
| UNIUSDT | 12% | 14% | 24% | 0% |  |
| ETHUSDT | 11% | 10% | 0% | 26% |  |
| BNBUSDT | 11% | 10% | 0% | 21% |  |
| ADAUSDT | 11% | 14% | 23% | 0% |  |
| XRPUSDT | 11% | 12% | 0% | 24% |  |
| APTUSDT | 10% | 10% | 0% | 26% |  |
| NEARUSDT | 10% | 11% | 25% | 0% |  |
| TRXUSDT | 10% | 13% | 0% | 23% |  |
| SOLUSDT | 10% | 9% | 0% | 23% |  |
| SEIUSDT | 10% | 9% | 0% | 22% |  |
| TIAUSDT | 9% | 9% | 0% | 25% |  |
| LTCUSDT | 9% | 10% | 0% | 25% |  |
| OPUSDT | 9% | 9% | 0% | 27% |  |
| LINKUSDT | 9% | 10% | 0% | 21% |  |
| ETCUSDT | 9% | 9% | 0% | 22% |  |
| WIFUSDT | 9% | 10% | 0% | 28% |  |
| DOTUSDT | 9% | 9% | 0% | 24% |  |
| FILUSDT | 8% | 9% | 0% | 22% |  |
| SUIUSDT | 8% | 10% | 0% | 25% |  |
| HBARUSDT | 7% | 9% | 0% | 21% |  |
| XLMUSDT | 7% | 9% | 0% | 20% |  |
