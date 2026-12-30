# Fast scouts (15-minute candles, 4-hour horizon) — forward record

Updated 2026-12-30 13:01 UTC. Predictions so far: 8981; scored (horizon passed): 8801. Current models trained to 2026-11-03; historical rows may use earlier models. Every prediction is written before its outcome is known. Information only: no bot trades these.


Prospective paper markouts: prospective_fastup_summary.json (separate hashed model cohorts; no real fills).
| Scout | forward AUC | flagged calls | hit rate when flagged | base rate | paper P&L of flags after costs |
|---|---|---|---|---|---|
| UpScout | 0.562 | 209 | 19.6% | 11.2% | -39 bp/trade |
| DownScout | 0.664 | 117 | 42.7% | 16.0% | -15 bp/trade |

Skill is real only if forward AUC stays above 0.55 and flagged hit rates stay above the base rate over hundreds of scored calls (history: UpScout AUC 0.61, DownScout 0.57 in 2025–26).

## What it said, and what came

| Scout | it said | it came | scored |
|---|---|---|---|
| UpScout | up to 10% | 8.7% | 3583 |
| UpScout | 10% to 20% | 12.3% | 4710 |
| UpScout | 20% to 30% | 19.1% | 439 |
| DownScout | up to 10% | 9.9% | 3419 |
| DownScout | 10% to 20% | 16.9% | 4658 |
| DownScout | 20% to 30% | 39.9% | 694 |

## Latest call (2026-12-30T12:45 UTC)

| coin | says up move 4h | says down move 4h | says trend turns up | says trend turns down | flags |
|---|---|---|---|---|---|
| 1000PEPEUSDT | 21% | 20% | 28% | 0% |  |
| TRXUSDT | 21% | 21% | 0% | 34% |  |
| BCHUSDT | 20% | 19% | 0% | 34% |  |
| HBARUSDT | 20% | 23% | 0% | 38% |  |
| SEIUSDT | 20% | 20% | 0% | 34% |  |
| OPUSDT | 20% | 23% | 0% | 40% | TURN↓ |
| BNBUSDT | 19% | 20% | 0% | 36% |  |
| SUIUSDT | 19% | 19% | 0% | 33% |  |
| AVAXUSDT | 19% | 21% | 0% | 35% |  |
| NEARUSDT | 19% | 24% | 0% | 39% | TURN↓ |
| ADAUSDT | 19% | 17% | 0% | 32% |  |
| ARBUSDT | 18% | 19% | 0% | 34% |  |
| DOTUSDT | 18% | 19% | 0% | 37% |  |
| ETCUSDT | 18% | 19% | 0% | 33% |  |
| ETHUSDT | 18% | 18% | 0% | 33% |  |
| LINKUSDT | 18% | 19% | 0% | 36% |  |
| BTCUSDT | 18% | 18% | 0% | 34% |  |
| SOLUSDT | 17% | 18% | 24% | 0% |  |
| DOGEUSDT | 17% | 18% | 0% | 33% |  |
| APTUSDT | 17% | 17% | 29% | 0% |  |
| ATOMUSDT | 17% | 16% | 0% | 30% |  |
| LTCUSDT | 17% | 20% | 0% | 34% |  |
| XLMUSDT | 17% | 21% | 0% | 38% |  |
| XRPUSDT | 17% | 20% | 25% | 0% |  |
| INJUSDT | 17% | 16% | 28% | 0% |  |
| FILUSDT | 16% | 17% | 0% | 32% |  |
| WIFUSDT | 16% | 20% | 30% | 0% |  |
| AAVEUSDT | 16% | 16% | 0% | 30% |  |
| UNIUSDT | 16% | 19% | 0% | 32% |  |
| TIAUSDT | 16% | 16% | 0% | 32% |  |
