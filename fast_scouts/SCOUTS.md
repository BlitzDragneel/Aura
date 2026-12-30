# Fast scouts (15-minute candles, 4-hour horizon) — forward record

Updated 2026-12-30 21:01 UTC. Predictions so far: 9251; scored (horizon passed): 9071. Current models trained to 2026-11-03; historical rows may use earlier models. Every prediction is written before its outcome is known. Information only: no bot trades these.


Prospective paper markouts: prospective_fastup_summary.json (separate hashed model cohorts; no real fills).
| Scout | forward AUC | flagged calls | hit rate when flagged | base rate | paper P&L of flags after costs |
|---|---|---|---|---|---|
| UpScout | 0.553 | 210 | 20.0% | 11.1% | -38 bp/trade |
| DownScout | 0.665 | 121 | 41.3% | 16.5% | -18 bp/trade |

Skill is real only if forward AUC stays above 0.55 and flagged hit rates stay above the base rate over hundreds of scored calls (history: UpScout AUC 0.61, DownScout 0.57 in 2025–26).

## What it said, and what came

| Scout | it said | it came | scored |
|---|---|---|---|
| UpScout | up to 10% | 8.8% | 3589 |
| UpScout | 10% to 20% | 12.0% | 4951 |
| UpScout | 20% to 30% | 18.4% | 462 |
| DownScout | up to 10% | 10.0% | 3434 |
| DownScout | 10% to 20% | 17.8% | 4865 |
| DownScout | 20% to 30% | 38.7% | 742 |

## Latest call (2026-12-30T20:45 UTC)

| coin | says up move 4h | says down move 4h | says trend turns up | says trend turns down | flags |
|---|---|---|---|---|---|
| NEARUSDT | 18% | 14% | 0% | 29% |  |
| TRXUSDT | 17% | 12% | 0% | 23% |  |
| SUIUSDT | 17% | 12% | 36% | 0% |  |
| XLMUSDT | 16% | 11% | 38% | 0% | TURN↑ |
| ETCUSDT | 15% | 13% | 32% | 0% |  |
| ARBUSDT | 14% | 12% | 31% | 0% |  |
| ATOMUSDT | 13% | 10% | 31% | 0% |  |
| XRPUSDT | 13% | 11% | 34% | 0% |  |
| HBARUSDT | 13% | 10% | 31% | 0% |  |
| AVAXUSDT | 13% | 10% | 32% | 0% |  |
| DOGEUSDT | 13% | 10% | 30% | 0% |  |
| SOLUSDT | 12% | 11% | 30% | 0% |  |
| LINKUSDT | 12% | 10% | 27% | 0% |  |
| BCHUSDT | 12% | 10% | 31% | 0% |  |
| SEIUSDT | 11% | 10% | 28% | 0% |  |
| 1000PEPEUSDT | 11% | 9% | 29% | 0% |  |
| APTUSDT | 11% | 10% | 28% | 0% |  |
| ETHUSDT | 11% | 10% | 28% | 0% |  |
| DOTUSDT | 11% | 10% | 28% | 0% |  |
| ADAUSDT | 11% | 10% | 29% | 0% |  |
| UNIUSDT | 11% | 9% | 26% | 0% |  |
| FILUSDT | 10% | 9% | 26% | 0% |  |
| BNBUSDT | 10% | 10% | 28% | 0% |  |
| OPUSDT | 10% | 9% | 28% | 0% |  |
| LTCUSDT | 9% | 10% | 28% | 0% |  |
| TIAUSDT | 9% | 9% | 25% | 0% |  |
| BTCUSDT | 9% | 10% | 26% | 0% |  |
| AAVEUSDT | 9% | 8% | 25% | 0% |  |
| INJUSDT | 8% | 8% | 23% | 0% |  |
| WIFUSDT | 7% | 8% | 21% | 0% |  |
