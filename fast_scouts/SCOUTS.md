# Fast scouts (15-minute candles, 4-hour horizon) — forward record

Updated 2026-12-31 12:01 UTC. Predictions so far: 9731; scored (horizon passed): 9581. Current models trained to 2026-11-03; historical rows may use earlier models. Every prediction is written before its outcome is known. Information only: no bot trades these.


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

## Latest call (2026-12-31T11:45 UTC)

| coin | says up move 4h | says down move 4h | says trend turns up | says trend turns down | flags |
|---|---|---|---|---|---|
| ATOMUSDT | 19% | 20% | 30% | 0% |  |
| TRXUSDT | 17% | 23% | 0% | 41% | TURN↓ |
| ADAUSDT | 16% | 19% | 25% | 0% |  |
| BTCUSDT | 16% | 16% | 23% | 0% |  |
| SOLUSDT | 15% | 21% | 0% | 36% |  |
| BNBUSDT | 15% | 16% | 24% | 0% |  |
| LTCUSDT | 15% | 19% | 29% | 0% |  |
| ETHUSDT | 15% | 17% | 21% | 0% |  |
| SEIUSDT | 14% | 15% | 0% | 31% |  |
| INJUSDT | 14% | 16% | 22% | 0% |  |
| XRPUSDT | 14% | 23% | 25% | 0% |  |
| SUIUSDT | 14% | 20% | 26% | 0% |  |
| BCHUSDT | 14% | 19% | 24% | 0% |  |
| TIAUSDT | 14% | 19% | 0% | 35% |  |
| UNIUSDT | 13% | 17% | 0% | 34% |  |
| AVAXUSDT | 13% | 21% | 23% | 0% |  |
| ETCUSDT | 13% | 19% | 25% | 0% |  |
| FILUSDT | 13% | 18% | 22% | 0% |  |
| APTUSDT | 13% | 19% | 25% | 0% |  |
| DOGEUSDT | 13% | 17% | 23% | 0% |  |
| DOTUSDT | 13% | 18% | 22% | 0% |  |
| AAVEUSDT | 12% | 16% | 21% | 0% |  |
| LINKUSDT | 12% | 19% | 22% | 0% |  |
| XLMUSDT | 12% | 22% | 24% | 0% |  |
| HBARUSDT | 11% | 18% | 22% | 0% |  |
| 1000PEPEUSDT | 11% | 17% | 19% | 0% |  |
| ARBUSDT | 11% | 18% | 23% | 0% |  |
| NEARUSDT | 11% | 13% | 0% | 30% |  |
| OPUSDT | 10% | 13% | 19% | 0% |  |
| WIFUSDT | 7% | 7% | 17% | 0% |  |
