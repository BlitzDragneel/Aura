# Fast scouts (15-minute candles, 4-hour horizon) — forward record

Updated 2027-01-02 10:55 UTC. Predictions so far: 11321; scored (horizon passed): 11141. Current models trained to 2026-11-03; historical rows may use earlier models. Every prediction is written before its outcome is known. Information only: no bot trades these.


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

## Latest call (2027-01-02T10:30 UTC)

| coin | says up move 4h | says down move 4h | says trend turns up | says trend turns down | flags |
|---|---|---|---|---|---|
| BTCUSDT | 16% | 12% | 0% | 26% |  |
| ATOMUSDT | 15% | 10% | 0% | 23% |  |
| ETHUSDT | 13% | 11% | 26% | 0% |  |
| DOGEUSDT | 13% | 10% | 0% | 21% |  |
| 1000PEPEUSDT | 13% | 12% | 0% | 22% |  |
| AVAXUSDT | 12% | 14% | 24% | 0% |  |
| INJUSDT | 12% | 13% | 25% | 0% |  |
| BNBUSDT | 12% | 10% | 0% | 22% |  |
| UNIUSDT | 12% | 13% | 24% | 0% |  |
| BCHUSDT | 12% | 11% | 0% | 24% |  |
| TRXUSDT | 11% | 15% | 26% | 0% |  |
| OPUSDT | 11% | 9% | 0% | 27% |  |
| XRPUSDT | 11% | 11% | 0% | 25% |  |
| SEIUSDT | 11% | 9% | 22% | 0% |  |
| ARBUSDT | 11% | 8% | 0% | 23% |  |
| AAVEUSDT | 10% | 13% | 23% | 0% |  |
| APTUSDT | 10% | 9% | 0% | 23% |  |
| SOLUSDT | 10% | 9% | 0% | 24% |  |
| ADAUSDT | 10% | 13% | 21% | 0% |  |
| LINKUSDT | 9% | 9% | 0% | 23% |  |
| LTCUSDT | 9% | 9% | 0% | 23% |  |
| NEARUSDT | 9% | 10% | 22% | 0% |  |
| FILUSDT | 8% | 8% | 0% | 22% |  |
| DOTUSDT | 8% | 8% | 0% | 27% |  |
| ETCUSDT | 8% | 8% | 0% | 22% |  |
| WIFUSDT | 8% | 8% | 0% | 22% |  |
| HBARUSDT | 8% | 9% | 0% | 22% |  |
| SUIUSDT | 8% | 10% | 0% | 26% |  |
| XLMUSDT | 7% | 9% | 18% | 0% |  |
| TIAUSDT | 7% | 7% | 0% | 21% |  |
