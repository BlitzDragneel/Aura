# Fast scouts (15-minute candles, 4-hour horizon) — forward record

Updated 2026-12-28 16:01 UTC. Predictions so far: 7421; scored (horizon passed): 7241. Current models trained to 2026-11-03; historical rows may use earlier models. Every prediction is written before its outcome is known. Information only: no bot trades these.


Prospective paper markouts: prospective_fastup_summary.json (separate hashed model cohorts; no real fills).
| Scout | forward AUC | flagged calls | hit rate when flagged | base rate | paper P&L of flags after costs |
|---|---|---|---|---|---|
| UpScout | 0.578 | 205 | 20.0% | 10.3% | -39 bp/trade |
| DownScout | 0.695 | 113 | 44.2% | 17.7% | -15 bp/trade |

Skill is real only if forward AUC stays above 0.55 and flagged hit rates stay above the base rate over hundreds of scored calls (history: UpScout AUC 0.61, DownScout 0.57 in 2025–26).

## What it said, and what came

| Scout | it said | it came | scored |
|---|---|---|---|
| UpScout | up to 10% | 8.0% | 3306 |
| UpScout | 10% to 20% | 11.4% | 3456 |
| UpScout | 20% to 30% | 19.0% | 410 |
| DownScout | up to 10% | 9.7% | 3208 |
| DownScout | 10% to 20% | 20.6% | 3386 |
| DownScout | 20% to 30% | 43.9% | 618 |

## Latest call (2026-12-28T15:45 UTC)

| coin | says up move 4h | says down move 4h | says trend turns up | says trend turns down | flags |
|---|---|---|---|---|---|
| TRXUSDT | 23% | 24% | 38% | 0% | TURN↑ |
| 1000PEPEUSDT | 21% | 19% | 0% | 28% |  |
| APTUSDT | 19% | 20% | 0% | 35% |  |
| ETCUSDT | 19% | 20% | 32% | 0% |  |
| XLMUSDT | 19% | 20% | 33% | 0% |  |
| BCHUSDT | 19% | 18% | 0% | 27% |  |
| INJUSDT | 18% | 16% | 0% | 30% |  |
| ADAUSDT | 18% | 18% | 32% | 0% |  |
| ARBUSDT | 18% | 20% | 0% | 36% |  |
| BTCUSDT | 18% | 19% | 0% | 31% |  |
| XRPUSDT | 18% | 20% | 32% | 0% |  |
| TIAUSDT | 18% | 17% | 0% | 29% |  |
| BNBUSDT | 18% | 17% | 0% | 29% |  |
| SOLUSDT | 17% | 17% | 0% | 29% |  |
| WIFUSDT | 17% | 18% | 31% | 0% |  |
| FILUSDT | 17% | 19% | 30% | 0% |  |
| SUIUSDT | 17% | 19% | 0% | 29% |  |
| AVAXUSDT | 16% | 17% | 0% | 30% |  |
| OPUSDT | 16% | 19% | 0% | 35% |  |
| ATOMUSDT | 15% | 18% | 0% | 28% |  |
| DOTUSDT | 15% | 17% | 0% | 27% |  |
| AAVEUSDT | 15% | 18% | 0% | 31% |  |
| DOGEUSDT | 15% | 17% | 0% | 26% |  |
| SEIUSDT | 15% | 18% | 31% | 0% |  |
| LINKUSDT | 15% | 17% | 0% | 34% |  |
| ETHUSDT | 14% | 17% | 0% | 29% |  |
| NEARUSDT | 14% | 16% | 0% | 31% |  |
| LTCUSDT | 14% | 17% | 31% | 0% |  |
| UNIUSDT | 14% | 14% | 0% | 30% |  |
| HBARUSDT | 13% | 16% | 0% | 32% |  |
