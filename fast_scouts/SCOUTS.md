# Fast scouts (15-minute candles, 4-hour horizon) — forward record

Updated 2026-12-28 08:01 UTC. Predictions so far: 7181; scored (horizon passed): 7031. Current models trained to 2026-11-03; historical rows may use earlier models. Every prediction is written before its outcome is known. Information only: no bot trades these.


Prospective paper markouts: prospective_fastup_summary.json (separate hashed model cohorts; no real fills).
| Scout | forward AUC | flagged calls | hit rate when flagged | base rate | paper P&L of flags after costs |
|---|---|---|---|---|---|
| UpScout | 0.585 | 187 | 20.3% | 10.5% | -46 bp/trade |
| DownScout | 0.701 | 113 | 44.2% | 17.6% | -15 bp/trade |

Skill is real only if forward AUC stays above 0.55 and flagged hit rates stay above the base rate over hundreds of scored calls (history: UpScout AUC 0.61, DownScout 0.57 in 2025–26).

## What it said, and what came

| Scout | it said | it came | scored |
|---|---|---|---|
| UpScout | up to 10% | 8.0% | 3306 |
| UpScout | 10% to 20% | 11.9% | 3301 |
| UpScout | 20% to 30% | 20.0% | 355 |
| DownScout | up to 10% | 9.7% | 3207 |
| DownScout | 10% to 20% | 20.5% | 3181 |
| DownScout | 20% to 30% | 44.0% | 614 |

## Latest call (2026-12-28T07:45 UTC)

| coin | says up move 4h | says down move 4h | says trend turns up | says trend turns down | flags |
|---|---|---|---|---|---|
| TRXUSDT | 26% | 18% | 42% | 0% | UP TURN↑ |
| 1000PEPEUSDT | 24% | 14% | 0% | 28% | UP |
| ARBUSDT | 24% | 16% | 37% | 0% | TURN↑ |
| ATOMUSDT | 22% | 16% | 37% | 0% | TURN↑ |
| XRPUSDT | 22% | 14% | 38% | 0% | TURN↑ |
| DOGEUSDT | 21% | 14% | 36% | 0% |  |
| SEIUSDT | 21% | 14% | 36% | 0% |  |
| ADAUSDT | 21% | 13% | 35% | 0% |  |
| LTCUSDT | 21% | 14% | 35% | 0% |  |
| OPUSDT | 21% | 14% | 36% | 0% |  |
| SOLUSDT | 21% | 15% | 36% | 0% |  |
| XLMUSDT | 21% | 15% | 36% | 0% |  |
| BCHUSDT | 20% | 14% | 36% | 0% |  |
| AAVEUSDT | 20% | 16% | 35% | 0% |  |
| BNBUSDT | 20% | 17% | 37% | 0% | TURN↑ |
| DOTUSDT | 20% | 15% | 35% | 0% |  |
| AVAXUSDT | 20% | 16% | 36% | 0% |  |
| ETHUSDT | 20% | 15% | 35% | 0% |  |
| WIFUSDT | 20% | 12% | 35% | 0% |  |
| ETCUSDT | 20% | 14% | 37% | 0% | TURN↑ |
| APTUSDT | 20% | 15% | 35% | 0% |  |
| BTCUSDT | 20% | 15% | 35% | 0% |  |
| INJUSDT | 20% | 13% | 34% | 0% |  |
| LINKUSDT | 20% | 14% | 37% | 0% | TURN↑ |
| FILUSDT | 20% | 13% | 36% | 0% |  |
| SUIUSDT | 20% | 14% | 35% | 0% |  |
| HBARUSDT | 20% | 13% | 37% | 0% | TURN↑ |
| NEARUSDT | 19% | 12% | 32% | 0% |  |
| UNIUSDT | 18% | 11% | 34% | 0% |  |
| TIAUSDT | 18% | 14% | 35% | 0% |  |
