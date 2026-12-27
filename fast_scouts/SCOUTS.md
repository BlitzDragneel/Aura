# Fast scouts (15-minute candles, 4-hour horizon) — forward record

Updated 2026-12-27 18:01 UTC. Predictions so far: 6671; scored (horizon passed): 6521. Current models trained to 2026-11-03; historical rows may use earlier models. Every prediction is written before its outcome is known. Information only: no bot trades these.


Prospective paper markouts: prospective_fastup_summary.json (separate hashed model cohorts; no real fills).
| Scout | forward AUC | flagged calls | hit rate when flagged | base rate | paper P&L of flags after costs |
|---|---|---|---|---|---|
| UpScout | 0.614 | 82 | 46.3% | 11.1% | +73 bp/trade |
| DownScout | 0.666 | 87 | 33.3% | 15.1% | -55 bp/trade |

Skill is real only if forward AUC stays above 0.55 and flagged hit rates stay above the base rate over hundreds of scored calls (history: UpScout AUC 0.61, DownScout 0.57 in 2025–26).

## What it said, and what came

| Scout | it said | it came | scored |
|---|---|---|---|
| UpScout | up to 10% | 8.0% | 3306 |
| UpScout | 10% to 20% | 12.9% | 2952 |
| UpScout | 20% to 30% | 28.5% | 249 |
| DownScout | up to 10% | 9.7% | 3207 |
| DownScout | 10% to 20% | 18.0% | 2832 |
| DownScout | 20% to 30% | 35.5% | 453 |

## Latest call (2026-12-27T17:45 UTC)

| coin | says up move 4h | says down move 4h | says trend turns up | says trend turns down | flags |
|---|---|---|---|---|---|
| BCHUSDT | 18% | 24% | 0% | 39% | TURN↓ |
| ETHUSDT | 17% | 22% | 0% | 37% |  |
| DOGEUSDT | 17% | 21% | 0% | 39% | TURN↓ |
| SOLUSDT | 17% | 23% | 0% | 36% |  |
| TRXUSDT | 16% | 20% | 32% | 0% |  |
| AAVEUSDT | 16% | 20% | 0% | 36% |  |
| XRPUSDT | 16% | 19% | 0% | 31% |  |
| BTCUSDT | 15% | 21% | 0% | 37% |  |
| NEARUSDT | 15% | 21% | 0% | 39% | TURN↓ |
| BNBUSDT | 15% | 20% | 0% | 35% |  |
| XLMUSDT | 15% | 19% | 30% | 0% |  |
| 1000PEPEUSDT | 15% | 21% | 0% | 40% | TURN↓ |
| SUIUSDT | 15% | 19% | 0% | 34% |  |
| ETCUSDT | 14% | 20% | 0% | 37% |  |
| INJUSDT | 14% | 19% | 0% | 36% |  |
| LINKUSDT | 14% | 20% | 0% | 31% |  |
| ADAUSDT | 14% | 19% | 0% | 33% |  |
| SEIUSDT | 14% | 20% | 26% | 0% |  |
| TIAUSDT | 14% | 18% | 0% | 33% |  |
| AVAXUSDT | 14% | 20% | 27% | 0% |  |
| LTCUSDT | 13% | 20% | 29% | 0% |  |
| HBARUSDT | 13% | 21% | 0% | 35% |  |
| ATOMUSDT | 13% | 17% | 30% | 0% |  |
| OPUSDT | 13% | 20% | 27% | 0% |  |
| WIFUSDT | 12% | 21% | 26% | 0% |  |
| DOTUSDT | 12% | 19% | 0% | 35% |  |
| ARBUSDT | 12% | 19% | 0% | 35% |  |
| APTUSDT | 12% | 17% | 0% | 30% |  |
| UNIUSDT | 12% | 17% | 25% | 0% |  |
| FILUSDT | 12% | 19% | 0% | 33% |  |
