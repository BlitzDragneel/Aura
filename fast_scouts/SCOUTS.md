# Fast scouts (15-minute candles, 4-hour horizon) — forward record

Updated 2026-12-31 11:01 UTC. Predictions so far: 9701; scored (horizon passed): 9581. Current models trained to 2026-11-03; historical rows may use earlier models. Every prediction is written before its outcome is known. Information only: no bot trades these.


Prospective paper markouts: prospective_fastup_summary.json (separate hashed model cohorts; no real fills).
| Scout | forward AUC | flagged calls | hit rate when flagged | base rate | paper P&L of flags after costs |
|---|---|---|---|---|---|
| UpScout | 0.575 | 210 | 20.0% | 12.6% | -38 bp/trade |
| DownScout | 0.662 | 121 | 41.3% | 16.1% | -18 bp/trade |

Skill is real only if forward AUC stays above 0.55 and flagged hit rates stay above the base rate over hundreds of scored calls (history: UpScout AUC 0.61, DownScout 0.57 in 2025–26).

## What it said, and what came

| Scout | it said | it came | scored |
|---|---|---|---|
| UpScout | up to 10% | 8.9% | 3677 |
| UpScout | 10% to 20% | 14.6% | 5362 |
| UpScout | 20% to 30% | 19.5% | 473 |
| DownScout | up to 10% | 10.1% | 3714 |
| DownScout | 10% to 20% | 17.2% | 5095 |
| DownScout | 20% to 30% | 38.7% | 742 |

## Latest call (2026-12-31T10:45 UTC)

| coin | says up move 4h | says down move 4h | says trend turns up | says trend turns down | flags |
|---|---|---|---|---|---|
| ATOMUSDT | 17% | 14% | 0% | 28% |  |
| TRXUSDT | 15% | 17% | 0% | 28% |  |
| SEIUSDT | 14% | 17% | 0% | 37% |  |
| LTCUSDT | 14% | 15% | 26% | 0% |  |
| BNBUSDT | 14% | 14% | 24% | 0% |  |
| ETCUSDT | 13% | 16% | 25% | 0% |  |
| BTCUSDT | 13% | 12% | 23% | 0% |  |
| XRPUSDT | 12% | 17% | 25% | 0% |  |
| ETHUSDT | 12% | 13% | 23% | 0% |  |
| ADAUSDT | 12% | 13% | 24% | 0% |  |
| DOGEUSDT | 12% | 13% | 23% | 0% |  |
| FILUSDT | 11% | 13% | 24% | 0% |  |
| XLMUSDT | 11% | 16% | 21% | 0% |  |
| INJUSDT | 11% | 12% | 22% | 0% |  |
| UNIUSDT | 11% | 16% | 0% | 34% |  |
| BCHUSDT | 11% | 14% | 25% | 0% |  |
| DOTUSDT | 11% | 12% | 22% | 0% |  |
| TIAUSDT | 11% | 15% | 0% | 31% |  |
| APTUSDT | 10% | 12% | 22% | 0% |  |
| SOLUSDT | 10% | 14% | 20% | 0% |  |
| SUIUSDT | 10% | 13% | 22% | 0% |  |
| LINKUSDT | 10% | 13% | 22% | 0% |  |
| AVAXUSDT | 10% | 15% | 22% | 0% |  |
| AAVEUSDT | 9% | 12% | 19% | 0% |  |
| HBARUSDT | 9% | 13% | 22% | 0% |  |
| NEARUSDT | 9% | 11% | 0% | 32% |  |
| OPUSDT | 9% | 12% | 20% | 0% |  |
| ARBUSDT | 9% | 14% | 22% | 0% |  |
| 1000PEPEUSDT | 9% | 12% | 19% | 0% |  |
| WIFUSDT | 6% | 6% | 16% | 0% |  |
