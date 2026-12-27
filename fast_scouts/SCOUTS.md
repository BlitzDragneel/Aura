# Fast scouts (15-minute candles, 4-hour horizon) — forward record

Updated 2026-12-27 19:01 UTC. Predictions so far: 6701; scored (horizon passed): 6551. Current models trained to 2026-11-03; historical rows may use earlier models. Every prediction is written before its outcome is known. Information only: no bot trades these.


Prospective paper markouts: prospective_fastup_summary.json (separate hashed model cohorts; no real fills).
| Scout | forward AUC | flagged calls | hit rate when flagged | base rate | paper P&L of flags after costs |
|---|---|---|---|---|---|
| UpScout | 0.614 | 82 | 46.3% | 11.1% | +73 bp/trade |
| DownScout | 0.665 | 87 | 33.3% | 15.1% | -55 bp/trade |

Skill is real only if forward AUC stays above 0.55 and flagged hit rates stay above the base rate over hundreds of scored calls (history: UpScout AUC 0.61, DownScout 0.57 in 2025–26).

## What it said, and what came

| Scout | it said | it came | scored |
|---|---|---|---|
| UpScout | up to 10% | 8.0% | 3306 |
| UpScout | 10% to 20% | 12.9% | 2981 |
| UpScout | 20% to 30% | 28.4% | 250 |
| DownScout | up to 10% | 9.7% | 3207 |
| DownScout | 10% to 20% | 17.9% | 2862 |
| DownScout | 20% to 30% | 35.5% | 453 |

## Latest call (2026-12-27T18:45 UTC)

| coin | says up move 4h | says down move 4h | says trend turns up | says trend turns down | flags |
|---|---|---|---|---|---|
| TRXUSDT | 20% | 21% | 33% | 0% |  |
| ETHUSDT | 20% | 17% | 0% | 33% |  |
| SOLUSDT | 20% | 18% | 0% | 33% |  |
| BNBUSDT | 19% | 17% | 0% | 31% |  |
| BCHUSDT | 19% | 18% | 0% | 33% |  |
| AAVEUSDT | 19% | 18% | 0% | 31% |  |
| BTCUSDT | 19% | 16% | 0% | 31% |  |
| LINKUSDT | 18% | 17% | 0% | 32% |  |
| XRPUSDT | 17% | 16% | 0% | 29% |  |
| ETCUSDT | 17% | 17% | 0% | 34% |  |
| LTCUSDT | 17% | 20% | 28% | 0% |  |
| HBARUSDT | 16% | 17% | 0% | 33% |  |
| XLMUSDT | 16% | 20% | 0% | 30% |  |
| SUIUSDT | 16% | 19% | 0% | 32% |  |
| SEIUSDT | 15% | 18% | 0% | 33% |  |
| DOGEUSDT | 15% | 20% | 0% | 35% |  |
| ATOMUSDT | 14% | 19% | 0% | 32% |  |
| APTUSDT | 14% | 18% | 0% | 34% |  |
| AVAXUSDT | 14% | 19% | 0% | 34% |  |
| OPUSDT | 13% | 21% | 0% | 34% |  |
| 1000PEPEUSDT | 13% | 20% | 0% | 36% |  |
| WIFUSDT | 13% | 18% | 26% | 0% |  |
| TIAUSDT | 13% | 17% | 0% | 32% |  |
| NEARUSDT | 13% | 21% | 0% | 38% | TURN↓ |
| UNIUSDT | 13% | 15% | 0% | 34% |  |
| INJUSDT | 13% | 19% | 0% | 33% |  |
| FILUSDT | 13% | 17% | 0% | 33% |  |
| ADAUSDT | 12% | 20% | 0% | 34% |  |
| ARBUSDT | 12% | 20% | 0% | 37% |  |
| DOTUSDT | 12% | 19% | 0% | 34% |  |
