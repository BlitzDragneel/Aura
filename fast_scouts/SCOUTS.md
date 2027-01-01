# Fast scouts (15-minute candles, 4-hour horizon) — forward record

Updated 2027-01-01 16:01 UTC. Predictions so far: 10691; scored (horizon passed): 10541. Current models trained to 2026-11-03; historical rows may use earlier models. Every prediction is written before its outcome is known. Information only: no bot trades these.


Prospective paper markouts: prospective_fastup_summary.json (separate hashed model cohorts; no real fills).
| Scout | forward AUC | flagged calls | hit rate when flagged | base rate | paper P&L of flags after costs |
|---|---|---|---|---|---|
| UpScout | 0.571 | 212 | 19.8% | 12.1% | -38 bp/trade |
| DownScout | 0.686 | 122 | 41.0% | 16.1% | -18 bp/trade |

Skill is real only if forward AUC stays above 0.55 and flagged hit rates stay above the base rate over hundreds of scored calls (history: UpScout AUC 0.61, DownScout 0.57 in 2025–26).

## What it said, and what came

| Scout | it said | it came | scored |
|---|---|---|---|
| UpScout | up to 10% | 9.0% | 4240 |
| UpScout | 10% to 20% | 13.8% | 5749 |
| UpScout | 20% to 30% | 19.0% | 483 |
| DownScout | up to 10% | 8.9% | 4263 |
| DownScout | 10% to 20% | 18.5% | 5474 |
| DownScout | 20% to 30% | 39.4% | 774 |

## Latest call (2027-01-01T15:45 UTC)

| coin | says up move 4h | says down move 4h | says trend turns up | says trend turns down | flags |
|---|---|---|---|---|---|
| TRXUSDT | 23% | 20% | 34% | 0% |  |
| ADAUSDT | 15% | 14% | 0% | 25% |  |
| AVAXUSDT | 15% | 13% | 0% | 24% |  |
| WIFUSDT | 14% | 12% | 0% | 24% |  |
| DOGEUSDT | 14% | 12% | 30% | 0% |  |
| ETHUSDT | 14% | 10% | 28% | 0% |  |
| TIAUSDT | 13% | 12% | 31% | 0% |  |
| UNIUSDT | 13% | 11% | 26% | 0% |  |
| DOTUSDT | 13% | 9% | 22% | 0% |  |
| NEARUSDT | 13% | 10% | 28% | 0% |  |
| AAVEUSDT | 13% | 10% | 30% | 0% |  |
| INJUSDT | 12% | 13% | 27% | 0% |  |
| SOLUSDT | 12% | 10% | 27% | 0% |  |
| BTCUSDT | 12% | 11% | 27% | 0% |  |
| OPUSDT | 12% | 9% | 29% | 0% |  |
| LINKUSDT | 12% | 10% | 29% | 0% |  |
| BNBUSDT | 12% | 10% | 28% | 0% |  |
| 1000PEPEUSDT | 12% | 12% | 27% | 0% |  |
| ETCUSDT | 12% | 9% | 26% | 0% |  |
| XRPUSDT | 12% | 10% | 27% | 0% |  |
| SUIUSDT | 11% | 9% | 0% | 23% |  |
| APTUSDT | 11% | 10% | 28% | 0% |  |
| BCHUSDT | 11% | 10% | 27% | 0% |  |
| SEIUSDT | 11% | 9% | 28% | 0% |  |
| XLMUSDT | 11% | 10% | 29% | 0% |  |
| HBARUSDT | 11% | 9% | 29% | 0% |  |
| ARBUSDT | 11% | 10% | 29% | 0% |  |
| LTCUSDT | 11% | 10% | 26% | 0% |  |
| ATOMUSDT | 10% | 9% | 26% | 0% |  |
| FILUSDT | 10% | 10% | 26% | 0% |  |
