# Fast scouts (15-minute candles, 4-hour horizon) — forward record

Updated 2027-01-02 00:01 UTC. Predictions so far: 10961; scored (horizon passed): 10781. Current models trained to 2026-11-03; historical rows may use earlier models. Every prediction is written before its outcome is known. Information only: no bot trades these.


Prospective paper markouts: prospective_fastup_summary.json (separate hashed model cohorts; no real fills).
| Scout | forward AUC | flagged calls | hit rate when flagged | base rate | paper P&L of flags after costs |
|---|---|---|---|---|---|
| UpScout | 0.568 | 215 | 19.5% | 11.9% | -38 bp/trade |
| DownScout | 0.671 | 123 | 41.5% | 16.7% | -15 bp/trade |

Skill is real only if forward AUC stays above 0.55 and flagged hit rates stay above the base rate over hundreds of scored calls (history: UpScout AUC 0.61, DownScout 0.57 in 2025–26).

## What it said, and what came

| Scout | it said | it came | scored |
|---|---|---|---|
| UpScout | up to 10% | 8.9% | 4281 |
| UpScout | 10% to 20% | 13.4% | 5931 |
| UpScout | 20% to 30% | 18.4% | 499 |
| DownScout | up to 10% | 9.9% | 4350 |
| DownScout | 10% to 20% | 18.8% | 5609 |
| DownScout | 20% to 30% | 39.0% | 792 |

## Latest call (2027-01-01T23:45 UTC)

| coin | says up move 4h | says down move 4h | says trend turns up | says trend turns down | flags |
|---|---|---|---|---|---|
| INJUSDT | 13% | 17% | 28% | 0% |  |
| TRXUSDT | 13% | 11% | 34% | 0% |  |
| ATOMUSDT | 13% | 11% | 30% | 0% |  |
| ETHUSDT | 12% | 12% | 28% | 0% |  |
| LTCUSDT | 12% | 12% | 30% | 0% |  |
| XRPUSDT | 12% | 12% | 32% | 0% |  |
| XLMUSDT | 12% | 11% | 31% | 0% |  |
| BTCUSDT | 12% | 12% | 29% | 0% |  |
| BNBUSDT | 12% | 12% | 31% | 0% |  |
| APTUSDT | 12% | 13% | 28% | 0% |  |
| ETCUSDT | 12% | 12% | 29% | 0% |  |
| ADAUSDT | 11% | 11% | 29% | 0% |  |
| SUIUSDT | 11% | 13% | 28% | 0% |  |
| AAVEUSDT | 11% | 12% | 29% | 0% |  |
| SOLUSDT | 11% | 11% | 30% | 0% |  |
| HBARUSDT | 11% | 11% | 29% | 0% |  |
| BCHUSDT | 10% | 11% | 27% | 0% |  |
| OPUSDT | 10% | 11% | 27% | 0% |  |
| DOTUSDT | 10% | 12% | 26% | 0% |  |
| 1000PEPEUSDT | 10% | 12% | 28% | 0% |  |
| AVAXUSDT | 10% | 12% | 28% | 0% |  |
| UNIUSDT | 10% | 10% | 26% | 0% |  |
| WIFUSDT | 9% | 11% | 27% | 0% |  |
| LINKUSDT | 9% | 11% | 28% | 0% |  |
| DOGEUSDT | 9% | 14% | 24% | 0% |  |
| NEARUSDT | 9% | 11% | 22% | 0% |  |
| FILUSDT | 9% | 11% | 26% | 0% |  |
| ARBUSDT | 8% | 11% | 27% | 0% |  |
| SEIUSDT | 8% | 10% | 26% | 0% |  |
| TIAUSDT | 7% | 10% | 25% | 0% |  |
