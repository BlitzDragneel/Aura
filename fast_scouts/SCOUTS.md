# Fast scouts (15-minute candles, 4-hour horizon) — forward record

Updated 2026-12-30 14:01 UTC. Predictions so far: 9011; scored (horizon passed): 8831. Current models trained to 2026-11-03; historical rows may use earlier models. Every prediction is written before its outcome is known. Information only: no bot trades these.


Prospective paper markouts: prospective_fastup_summary.json (separate hashed model cohorts; no real fills).
| Scout | forward AUC | flagged calls | hit rate when flagged | base rate | paper P&L of flags after costs |
|---|---|---|---|---|---|
| UpScout | 0.562 | 209 | 19.6% | 11.2% | -39 bp/trade |
| DownScout | 0.664 | 117 | 42.7% | 15.9% | -15 bp/trade |

Skill is real only if forward AUC stays above 0.55 and flagged hit rates stay above the base rate over hundreds of scored calls (history: UpScout AUC 0.61, DownScout 0.57 in 2025–26).

## What it said, and what came

| Scout | it said | it came | scored |
|---|---|---|---|
| UpScout | up to 10% | 8.8% | 3587 |
| UpScout | 10% to 20% | 12.4% | 4736 |
| UpScout | 20% to 30% | 19.1% | 439 |
| DownScout | up to 10% | 9.9% | 3430 |
| DownScout | 10% to 20% | 16.8% | 4677 |
| DownScout | 20% to 30% | 39.9% | 694 |

## Latest call (2026-12-30T13:45 UTC)

| coin | says up move 4h | says down move 4h | says trend turns up | says trend turns down | flags |
|---|---|---|---|---|---|
| BTCUSDT | 21% | 19% | 31% | 0% |  |
| BCHUSDT | 21% | 21% | 0% | 35% |  |
| ETHUSDT | 21% | 19% | 0% | 31% |  |
| SUIUSDT | 21% | 19% | 0% | 32% |  |
| FILUSDT | 21% | 19% | 0% | 30% |  |
| TRXUSDT | 20% | 21% | 0% | 33% |  |
| 1000PEPEUSDT | 20% | 20% | 0% | 34% |  |
| AAVEUSDT | 20% | 21% | 0% | 35% |  |
| SEIUSDT | 20% | 19% | 0% | 33% |  |
| ARBUSDT | 20% | 19% | 0% | 34% |  |
| ADAUSDT | 20% | 19% | 0% | 31% |  |
| HBARUSDT | 20% | 22% | 0% | 35% |  |
| ETCUSDT | 20% | 19% | 0% | 30% |  |
| OPUSDT | 20% | 22% | 0% | 38% | TURN↓ |
| AVAXUSDT | 20% | 19% | 0% | 33% |  |
| BNBUSDT | 19% | 19% | 29% | 0% |  |
| LINKUSDT | 19% | 19% | 29% | 0% |  |
| DOGEUSDT | 18% | 17% | 0% | 30% |  |
| DOTUSDT | 18% | 16% | 0% | 30% |  |
| SOLUSDT | 18% | 18% | 0% | 27% |  |
| APTUSDT | 18% | 18% | 29% | 0% |  |
| XLMUSDT | 18% | 21% | 0% | 34% |  |
| UNIUSDT | 18% | 20% | 0% | 32% |  |
| ATOMUSDT | 17% | 13% | 0% | 25% |  |
| XRPUSDT | 17% | 20% | 29% | 0% |  |
| LTCUSDT | 17% | 18% | 0% | 30% |  |
| INJUSDT | 16% | 15% | 28% | 0% |  |
| TIAUSDT | 16% | 17% | 0% | 29% |  |
| NEARUSDT | 15% | 21% | 0% | 35% |  |
| WIFUSDT | 14% | 18% | 29% | 0% |  |
