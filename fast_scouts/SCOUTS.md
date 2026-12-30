# Fast scouts (15-minute candles, 4-hour horizon) — forward record

Updated 2026-12-30 12:01 UTC. Predictions so far: 8951; scored (horizon passed): 8771. Current models trained to 2026-11-03; historical rows may use earlier models. Every prediction is written before its outcome is known. Information only: no bot trades these.


Prospective paper markouts: prospective_fastup_summary.json (separate hashed model cohorts; no real fills).
| Scout | forward AUC | flagged calls | hit rate when flagged | base rate | paper P&L of flags after costs |
|---|---|---|---|---|---|
| UpScout | 0.562 | 209 | 19.6% | 11.2% | -39 bp/trade |
| DownScout | 0.663 | 117 | 42.7% | 16.0% | -15 bp/trade |

Skill is real only if forward AUC stays above 0.55 and flagged hit rates stay above the base rate over hundreds of scored calls (history: UpScout AUC 0.61, DownScout 0.57 in 2025–26).

## What it said, and what came

| Scout | it said | it came | scored |
|---|---|---|---|
| UpScout | up to 10% | 8.7% | 3579 |
| UpScout | 10% to 20% | 12.4% | 4684 |
| UpScout | 20% to 30% | 19.1% | 439 |
| DownScout | up to 10% | 10.0% | 3397 |
| DownScout | 10% to 20% | 16.9% | 4650 |
| DownScout | 20% to 30% | 39.9% | 694 |

## Latest call (2026-12-30T11:45 UTC)

| coin | says up move 4h | says down move 4h | says trend turns up | says trend turns down | flags |
|---|---|---|---|---|---|
| OPUSDT | 23% | 30% | 0% | 41% | DOWN TURN↓ |
| BCHUSDT | 21% | 21% | 0% | 35% |  |
| AVAXUSDT | 20% | 21% | 0% | 36% |  |
| ETHUSDT | 20% | 20% | 0% | 35% |  |
| BTCUSDT | 20% | 20% | 0% | 31% |  |
| 1000PEPEUSDT | 20% | 19% | 30% | 0% |  |
| SUIUSDT | 20% | 20% | 0% | 33% |  |
| DOGEUSDT | 19% | 20% | 0% | 34% |  |
| SOLUSDT | 19% | 21% | 0% | 36% |  |
| NEARUSDT | 19% | 26% | 0% | 39% | DOWN TURN↓ |
| ADAUSDT | 19% | 19% | 0% | 34% |  |
| BNBUSDT | 19% | 20% | 0% | 35% |  |
| SEIUSDT | 19% | 19% | 0% | 34% |  |
| APTUSDT | 19% | 19% | 0% | 34% |  |
| LINKUSDT | 19% | 20% | 0% | 35% |  |
| ARBUSDT | 19% | 20% | 0% | 36% |  |
| DOTUSDT | 18% | 22% | 0% | 38% | TURN↓ |
| HBARUSDT | 18% | 23% | 0% | 35% |  |
| INJUSDT | 18% | 18% | 30% | 0% |  |
| XRPUSDT | 18% | 19% | 0% | 31% |  |
| ETCUSDT | 18% | 20% | 0% | 36% |  |
| LTCUSDT | 18% | 21% | 0% | 33% |  |
| FILUSDT | 17% | 19% | 0% | 34% |  |
| ATOMUSDT | 17% | 18% | 0% | 32% |  |
| AAVEUSDT | 17% | 20% | 0% | 32% |  |
| XLMUSDT | 17% | 21% | 0% | 36% |  |
| UNIUSDT | 16% | 20% | 0% | 32% |  |
| TIAUSDT | 16% | 19% | 22% | 0% |  |
| WIFUSDT | 14% | 16% | 28% | 0% |  |
| TRXUSDT | 14% | 13% | 26% | 0% |  |
