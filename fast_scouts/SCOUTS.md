# Fast scouts (15-minute candles, 4-hour horizon) — forward record

Updated 2026-12-27 20:01 UTC. Predictions so far: 6731; scored (horizon passed): 6581. Current models trained to 2026-11-03; historical rows may use earlier models. Every prediction is written before its outcome is known. Information only: no bot trades these.


Prospective paper markouts: prospective_fastup_summary.json (separate hashed model cohorts; no real fills).
| Scout | forward AUC | flagged calls | hit rate when flagged | base rate | paper P&L of flags after costs |
|---|---|---|---|---|---|
| UpScout | 0.613 | 82 | 46.3% | 11.1% | +73 bp/trade |
| DownScout | 0.663 | 87 | 33.3% | 15.0% | -55 bp/trade |

Skill is real only if forward AUC stays above 0.55 and flagged hit rates stay above the base rate over hundreds of scored calls (history: UpScout AUC 0.61, DownScout 0.57 in 2025–26).

## What it said, and what came

| Scout | it said | it came | scored |
|---|---|---|---|
| UpScout | up to 10% | 8.0% | 3306 |
| UpScout | 10% to 20% | 12.9% | 3011 |
| UpScout | 20% to 30% | 28.4% | 250 |
| DownScout | up to 10% | 9.7% | 3207 |
| DownScout | 10% to 20% | 17.7% | 2891 |
| DownScout | 20% to 30% | 35.5% | 454 |

## Latest call (2026-12-27T19:45 UTC)

| coin | says up move 4h | says down move 4h | says trend turns up | says trend turns down | flags |
|---|---|---|---|---|---|
| TRXUSDT | 19% | 19% | 32% | 0% |  |
| BNBUSDT | 18% | 15% | 0% | 29% |  |
| ETHUSDT | 18% | 14% | 0% | 29% |  |
| BTCUSDT | 17% | 13% | 0% | 29% |  |
| SOLUSDT | 17% | 15% | 0% | 30% |  |
| BCHUSDT | 17% | 16% | 0% | 31% |  |
| AAVEUSDT | 17% | 16% | 0% | 30% |  |
| LINKUSDT | 17% | 17% | 0% | 31% |  |
| HBARUSDT | 16% | 14% | 0% | 29% |  |
| LTCUSDT | 16% | 17% | 26% | 0% |  |
| XRPUSDT | 16% | 16% | 0% | 30% |  |
| ETCUSDT | 16% | 17% | 0% | 34% |  |
| SUIUSDT | 15% | 18% | 0% | 31% |  |
| XLMUSDT | 15% | 20% | 0% | 33% |  |
| ATOMUSDT | 14% | 17% | 0% | 33% |  |
| SEIUSDT | 13% | 19% | 0% | 34% |  |
| WIFUSDT | 13% | 18% | 27% | 0% |  |
| UNIUSDT | 13% | 15% | 0% | 31% |  |
| DOGEUSDT | 13% | 20% | 0% | 34% |  |
| TIAUSDT | 12% | 15% | 0% | 29% |  |
| NEARUSDT | 12% | 22% | 0% | 40% | TURN↓ |
| INJUSDT | 12% | 17% | 0% | 33% |  |
| AVAXUSDT | 12% | 17% | 0% | 33% |  |
| 1000PEPEUSDT | 12% | 20% | 0% | 35% |  |
| OPUSDT | 11% | 19% | 0% | 33% |  |
| ADAUSDT | 11% | 18% | 0% | 33% |  |
| ARBUSDT | 11% | 20% | 0% | 36% |  |
| APTUSDT | 11% | 18% | 0% | 34% |  |
| DOTUSDT | 11% | 20% | 0% | 35% |  |
| FILUSDT | 11% | 16% | 0% | 29% |  |
