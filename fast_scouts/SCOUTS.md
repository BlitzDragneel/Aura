# Fast scouts (15-minute candles, 4-hour horizon) — forward record

Updated 2026-12-28 12:01 UTC. Predictions so far: 7301; scored (horizon passed): 7151. Current models trained to 2026-11-03; historical rows may use earlier models. Every prediction is written before its outcome is known. Information only: no bot trades these.


Prospective paper markouts: prospective_fastup_summary.json (separate hashed model cohorts; no real fills).
| Scout | forward AUC | flagged calls | hit rate when flagged | base rate | paper P&L of flags after costs |
|---|---|---|---|---|---|
| UpScout | 0.582 | 205 | 20.0% | 10.4% | -39 bp/trade |
| DownScout | 0.698 | 113 | 44.2% | 17.9% | -15 bp/trade |

Skill is real only if forward AUC stays above 0.55 and flagged hit rates stay above the base rate over hundreds of scored calls (history: UpScout AUC 0.61, DownScout 0.57 in 2025–26).

## What it said, and what came

| Scout | it said | it came | scored |
|---|---|---|---|
| UpScout | up to 10% | 8.0% | 3306 |
| UpScout | 10% to 20% | 11.7% | 3370 |
| UpScout | 20% to 30% | 19.2% | 406 |
| DownScout | up to 10% | 9.7% | 3208 |
| DownScout | 10% to 20% | 21.1% | 3299 |
| DownScout | 20% to 30% | 43.9% | 615 |

## Latest call (2026-12-28T11:45 UTC)

| coin | says up move 4h | says down move 4h | says trend turns up | says trend turns down | flags |
|---|---|---|---|---|---|
| TRXUSDT | 23% | 22% | 37% | 0% | TURN↑ |
| ARBUSDT | 19% | 16% | 32% | 0% |  |
| BCHUSDT | 19% | 19% | 0% | 34% |  |
| XLMUSDT | 19% | 19% | 34% | 0% |  |
| SEIUSDT | 19% | 20% | 0% | 32% |  |
| XRPUSDT | 18% | 18% | 0% | 33% |  |
| BNBUSDT | 18% | 20% | 0% | 34% |  |
| DOGEUSDT | 17% | 19% | 0% | 32% |  |
| ATOMUSDT | 17% | 21% | 0% | 35% |  |
| 1000PEPEUSDT | 17% | 19% | 32% | 0% |  |
| ADAUSDT | 17% | 20% | 0% | 34% |  |
| AAVEUSDT | 17% | 18% | 0% | 30% |  |
| AVAXUSDT | 17% | 19% | 0% | 33% |  |
| BTCUSDT | 16% | 20% | 0% | 35% |  |
| HBARUSDT | 16% | 19% | 0% | 32% |  |
| ETHUSDT | 16% | 17% | 0% | 32% |  |
| SUIUSDT | 16% | 19% | 0% | 23% |  |
| UNIUSDT | 16% | 15% | 0% | 31% |  |
| SOLUSDT | 16% | 19% | 0% | 34% |  |
| FILUSDT | 15% | 18% | 0% | 31% |  |
| LTCUSDT | 15% | 17% | 33% | 0% |  |
| ETCUSDT | 15% | 20% | 0% | 30% |  |
| WIFUSDT | 15% | 18% | 0% | 32% |  |
| LINKUSDT | 15% | 18% | 0% | 29% |  |
| TIAUSDT | 15% | 17% | 0% | 31% |  |
| OPUSDT | 14% | 18% | 0% | 26% |  |
| DOTUSDT | 14% | 18% | 0% | 31% |  |
| APTUSDT | 13% | 17% | 0% | 32% |  |
| INJUSDT | 13% | 17% | 27% | 0% |  |
| NEARUSDT | 12% | 17% | 0% | 34% |  |
