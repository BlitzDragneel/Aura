# Fast scouts (15-minute candles, 4-hour horizon) — forward record

Updated 2027-01-01 01:01 UTC. Predictions so far: 10211; scored (horizon passed): 10001. Current models trained to 2026-11-03; historical rows may use earlier models. Every prediction is written before its outcome is known. Information only: no bot trades these.


Prospective paper markouts: prospective_fastup_summary.json (separate hashed model cohorts; no real fills).
| Scout | forward AUC | flagged calls | hit rate when flagged | base rate | paper P&L of flags after costs |
|---|---|---|---|---|---|
| UpScout | 0.574 | 210 | 20.0% | 12.2% | -38 bp/trade |
| DownScout | 0.676 | 122 | 41.0% | 16.9% | -18 bp/trade |

Skill is real only if forward AUC stays above 0.55 and flagged hit rates stay above the base rate over hundreds of scored calls (history: UpScout AUC 0.61, DownScout 0.57 in 2025–26).

## What it said, and what came

| Scout | it said | it came | scored |
|---|---|---|---|
| UpScout | up to 10% | 8.7% | 3817 |
| UpScout | 10% to 20% | 13.9% | 5639 |
| UpScout | 20% to 30% | 19.3% | 476 |
| DownScout | up to 10% | 9.8% | 3858 |
| DownScout | 10% to 20% | 18.9% | 5348 |
| DownScout | 20% to 30% | 39.7% | 765 |

## Latest call (2027-01-01T00:45 UTC)

| coin | says up move 4h | says down move 4h | says trend turns up | says trend turns down | flags |
|---|---|---|---|---|---|
| TRXUSDT | 11% | 9% | 26% | 0% |  |
| FILUSDT | 10% | 9% | 0% | 27% |  |
| SUIUSDT | 8% | 9% | 24% | 0% |  |
| ETHUSDT | 8% | 10% | 0% | 27% |  |
| SOLUSDT | 8% | 9% | 0% | 22% |  |
| AAVEUSDT | 8% | 8% | 0% | 24% |  |
| XLMUSDT | 8% | 10% | 24% | 0% |  |
| BNBUSDT | 8% | 9% | 0% | 24% |  |
| SEIUSDT | 8% | 8% | 0% | 25% |  |
| ADAUSDT | 8% | 10% | 0% | 27% |  |
| AVAXUSDT | 7% | 8% | 0% | 21% |  |
| INJUSDT | 7% | 8% | 22% | 0% |  |
| BTCUSDT | 7% | 8% | 21% | 0% |  |
| LINKUSDT | 7% | 8% | 23% | 0% |  |
| TIAUSDT | 7% | 8% | 0% | 28% |  |
| ETCUSDT | 7% | 8% | 21% | 0% |  |
| WIFUSDT | 7% | 8% | 0% | 20% |  |
| ATOMUSDT | 7% | 6% | 21% | 0% |  |
| BCHUSDT | 7% | 8% | 21% | 0% |  |
| UNIUSDT | 7% | 7% | 0% | 23% |  |
| XRPUSDT | 7% | 8% | 22% | 0% |  |
| HBARUSDT | 7% | 9% | 24% | 0% |  |
| APTUSDT | 7% | 7% | 20% | 0% |  |
| DOGEUSDT | 7% | 9% | 0% | 25% |  |
| LTCUSDT | 7% | 8% | 0% | 20% |  |
| 1000PEPEUSDT | 6% | 7% | 0% | 19% |  |
| DOTUSDT | 6% | 6% | 19% | 0% |  |
| NEARUSDT | 6% | 6% | 19% | 0% |  |
| ARBUSDT | 6% | 5% | 21% | 0% |  |
| OPUSDT | 5% | 4% | 17% | 0% |  |
