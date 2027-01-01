# Fast scouts (15-minute candles, 4-hour horizon) — forward record

Updated 2027-01-01 22:01 UTC. Predictions so far: 10871; scored (horizon passed): 10721. Current models trained to 2026-11-03; historical rows may use earlier models. Every prediction is written before its outcome is known. Information only: no bot trades these.


Prospective paper markouts: prospective_fastup_summary.json (separate hashed model cohorts; no real fills).
| Scout | forward AUC | flagged calls | hit rate when flagged | base rate | paper P&L of flags after costs |
|---|---|---|---|---|---|
| UpScout | 0.567 | 215 | 19.5% | 11.9% | -38 bp/trade |
| DownScout | 0.679 | 123 | 41.5% | 16.2% | -15 bp/trade |

Skill is real only if forward AUC stays above 0.55 and flagged hit rates stay above the base rate over hundreds of scored calls (history: UpScout AUC 0.61, DownScout 0.57 in 2025–26).

## What it said, and what came

| Scout | it said | it came | scored |
|---|---|---|---|
| UpScout | up to 10% | 9.0% | 4252 |
| UpScout | 10% to 20% | 13.5% | 5900 |
| UpScout | 20% to 30% | 18.4% | 499 |
| DownScout | up to 10% | 9.3% | 4320 |
| DownScout | 10% to 20% | 18.4% | 5579 |
| DownScout | 20% to 30% | 39.0% | 792 |

## Latest call (2027-01-01T21:45 UTC)

| coin | says up move 4h | says down move 4h | says trend turns up | says trend turns down | flags |
|---|---|---|---|---|---|
| BNBUSDT | 19% | 19% | 37% | 0% | TURN↑ |
| APTUSDT | 18% | 16% | 34% | 0% |  |
| XLMUSDT | 18% | 18% | 36% | 0% |  |
| BTCUSDT | 18% | 18% | 35% | 0% |  |
| INJUSDT | 18% | 17% | 33% | 0% |  |
| AAVEUSDT | 18% | 16% | 34% | 0% |  |
| ETHUSDT | 17% | 16% | 33% | 0% |  |
| LINKUSDT | 17% | 15% | 33% | 0% |  |
| DOGEUSDT | 17% | 18% | 33% | 0% |  |
| ADAUSDT | 17% | 14% | 32% | 0% |  |
| UNIUSDT | 17% | 15% | 33% | 0% |  |
| ETCUSDT | 16% | 16% | 35% | 0% |  |
| AVAXUSDT | 16% | 14% | 34% | 0% |  |
| ARBUSDT | 16% | 14% | 34% | 0% |  |
| 1000PEPEUSDT | 16% | 18% | 34% | 0% |  |
| SUIUSDT | 16% | 13% | 34% | 0% |  |
| XRPUSDT | 16% | 14% | 35% | 0% |  |
| BCHUSDT | 15% | 14% | 33% | 0% |  |
| HBARUSDT | 15% | 15% | 33% | 0% |  |
| DOTUSDT | 15% | 13% | 33% | 0% |  |
| LTCUSDT | 15% | 16% | 32% | 0% |  |
| WIFUSDT | 15% | 13% | 30% | 0% |  |
| FILUSDT | 14% | 12% | 32% | 0% |  |
| SOLUSDT | 14% | 14% | 33% | 0% |  |
| OPUSDT | 14% | 13% | 33% | 0% |  |
| TRXUSDT | 13% | 15% | 31% | 0% |  |
| NEARUSDT | 13% | 12% | 30% | 0% |  |
| TIAUSDT | 12% | 13% | 31% | 0% |  |
| SEIUSDT | 11% | 12% | 32% | 0% |  |
| ATOMUSDT | 9% | 12% | 31% | 0% |  |
