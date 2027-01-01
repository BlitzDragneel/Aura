# Fast scouts (15-minute candles, 4-hour horizon) — forward record

Updated 2027-01-01 10:01 UTC. Predictions so far: 10511; scored (horizon passed): 10331. Current models trained to 2026-11-03; historical rows may use earlier models. Every prediction is written before its outcome is known. Information only: no bot trades these.


Prospective paper markouts: prospective_fastup_summary.json (separate hashed model cohorts; no real fills).
| Scout | forward AUC | flagged calls | hit rate when flagged | base rate | paper P&L of flags after costs |
|---|---|---|---|---|---|
| UpScout | 0.579 | 210 | 20.0% | 11.9% | -38 bp/trade |
| DownScout | 0.684 | 122 | 41.0% | 16.4% | -18 bp/trade |

Skill is real only if forward AUC stays above 0.55 and flagged hit rates stay above the base rate over hundreds of scored calls (history: UpScout AUC 0.61, DownScout 0.57 in 2025–26).

## What it said, and what came

| Scout | it said | it came | scored |
|---|---|---|---|
| UpScout | up to 10% | 8.4% | 4107 |
| UpScout | 10% to 20% | 13.8% | 5679 |
| UpScout | 20% to 30% | 19.3% | 476 |
| DownScout | up to 10% | 9.1% | 4137 |
| DownScout | 10% to 20% | 18.7% | 5399 |
| DownScout | 20% to 30% | 39.7% | 765 |

## Latest call (2027-01-01T09:45 UTC)

| coin | says up move 4h | says down move 4h | says trend turns up | says trend turns down | flags |
|---|---|---|---|---|---|
| TRXUSDT | 23% | 15% | 0% | 33% |  |
| NEARUSDT | 16% | 17% | 0% | 36% |  |
| TIAUSDT | 15% | 14% | 0% | 31% |  |
| FILUSDT | 12% | 12% | 25% | 0% |  |
| AAVEUSDT | 11% | 10% | 0% | 29% |  |
| SEIUSDT | 11% | 10% | 0% | 24% |  |
| ETHUSDT | 10% | 10% | 0% | 28% |  |
| UNIUSDT | 10% | 9% | 0% | 25% |  |
| OPUSDT | 10% | 11% | 0% | 28% |  |
| ADAUSDT | 10% | 10% | 0% | 27% |  |
| 1000PEPEUSDT | 10% | 10% | 0% | 25% |  |
| INJUSDT | 10% | 11% | 21% | 0% |  |
| DOTUSDT | 9% | 10% | 0% | 25% |  |
| APTUSDT | 9% | 10% | 0% | 24% |  |
| SOLUSDT | 9% | 9% | 0% | 23% |  |
| BNBUSDT | 9% | 8% | 0% | 23% |  |
| ATOMUSDT | 9% | 10% | 0% | 24% |  |
| XLMUSDT | 9% | 10% | 0% | 24% |  |
| BCHUSDT | 9% | 9% | 0% | 23% |  |
| DOGEUSDT | 9% | 10% | 0% | 25% |  |
| LTCUSDT | 8% | 9% | 0% | 23% |  |
| AVAXUSDT | 8% | 9% | 0% | 22% |  |
| SUIUSDT | 8% | 8% | 0% | 24% |  |
| LINKUSDT | 8% | 9% | 0% | 24% |  |
| ETCUSDT | 8% | 9% | 0% | 23% |  |
| WIFUSDT | 8% | 9% | 0% | 24% |  |
| XRPUSDT | 7% | 8% | 0% | 23% |  |
| ARBUSDT | 7% | 7% | 0% | 19% |  |
| HBARUSDT | 6% | 7% | 0% | 22% |  |
| BTCUSDT | 6% | 6% | 0% | 20% |  |
