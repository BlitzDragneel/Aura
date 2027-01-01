# Fast scouts (15-minute candles, 4-hour horizon) — forward record

Updated 2027-01-01 13:01 UTC. Predictions so far: 10601; scored (horizon passed): 10421. Current models trained to 2026-11-03; historical rows may use earlier models. Every prediction is written before its outcome is known. Information only: no bot trades these.


Prospective paper markouts: prospective_fastup_summary.json (separate hashed model cohorts; no real fills).
| Scout | forward AUC | flagged calls | hit rate when flagged | base rate | paper P&L of flags after costs |
|---|---|---|---|---|---|
| UpScout | 0.576 | 210 | 20.0% | 12.0% | -38 bp/trade |
| DownScout | 0.686 | 122 | 41.0% | 16.3% | -18 bp/trade |

Skill is real only if forward AUC stays above 0.55 and flagged hit rates stay above the base rate over hundreds of scored calls (history: UpScout AUC 0.61, DownScout 0.57 in 2025–26).

## What it said, and what came

| Scout | it said | it came | scored |
|---|---|---|---|
| UpScout | up to 10% | 8.7% | 4192 |
| UpScout | 10% to 20% | 13.8% | 5684 |
| UpScout | 20% to 30% | 19.3% | 476 |
| DownScout | up to 10% | 9.0% | 4216 |
| DownScout | 10% to 20% | 18.7% | 5410 |
| DownScout | 20% to 30% | 39.7% | 765 |

## Latest call (2027-01-01T12:45 UTC)

| coin | says up move 4h | says down move 4h | says trend turns up | says trend turns down | flags |
|---|---|---|---|---|---|
| TRXUSDT | 26% | 22% | 0% | 35% | UP |
| TIAUSDT | 23% | 26% | 0% | 36% | DOWN |
| ADAUSDT | 22% | 21% | 0% | 35% |  |
| UNIUSDT | 22% | 22% | 0% | 35% |  |
| ETHUSDT | 21% | 20% | 0% | 31% |  |
| AAVEUSDT | 20% | 21% | 0% | 34% |  |
| DOTUSDT | 20% | 20% | 0% | 32% |  |
| SOLUSDT | 20% | 20% | 0% | 33% |  |
| INJUSDT | 19% | 21% | 0% | 36% |  |
| OPUSDT | 19% | 18% | 0% | 32% |  |
| NEARUSDT | 19% | 23% | 0% | 35% |  |
| FILUSDT | 19% | 20% | 0% | 34% |  |
| WIFUSDT | 19% | 20% | 0% | 35% |  |
| SEIUSDT | 19% | 19% | 0% | 32% |  |
| ETCUSDT | 19% | 19% | 0% | 31% |  |
| APTUSDT | 18% | 20% | 0% | 34% |  |
| BCHUSDT | 18% | 16% | 0% | 30% |  |
| AVAXUSDT | 18% | 17% | 0% | 28% |  |
| LINKUSDT | 17% | 18% | 0% | 31% |  |
| HBARUSDT | 16% | 17% | 0% | 32% |  |
| SUIUSDT | 16% | 17% | 0% | 30% |  |
| 1000PEPEUSDT | 16% | 22% | 30% | 0% |  |
| ARBUSDT | 15% | 20% | 0% | 35% |  |
| DOGEUSDT | 15% | 17% | 0% | 32% |  |
| XRPUSDT | 15% | 16% | 0% | 29% |  |
| LTCUSDT | 14% | 16% | 0% | 29% |  |
| XLMUSDT | 13% | 15% | 0% | 28% |  |
| ATOMUSDT | 12% | 13% | 0% | 25% |  |
| BNBUSDT | 11% | 11% | 24% | 0% |  |
| BTCUSDT | 10% | 10% | 24% | 0% |  |
