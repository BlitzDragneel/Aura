# Fast scouts (15-minute candles, 4-hour horizon) — forward record

Updated 2026-12-28 01:01 UTC. Predictions so far: 6941; scored (horizon passed): 6791. Current models trained to 2026-11-03; historical rows may use earlier models. Every prediction is written before its outcome is known. Information only: no bot trades these.


Prospective paper markouts: prospective_fastup_summary.json (separate hashed model cohorts; no real fills).
| Scout | forward AUC | flagged calls | hit rate when flagged | base rate | paper P&L of flags after costs |
|---|---|---|---|---|---|
| UpScout | 0.603 | 104 | 36.5% | 10.8% | +26 bp/trade |
| DownScout | 0.687 | 91 | 36.3% | 16.4% | -47 bp/trade |

Skill is real only if forward AUC stays above 0.55 and flagged hit rates stay above the base rate over hundreds of scored calls (history: UpScout AUC 0.61, DownScout 0.57 in 2025–26).

## What it said, and what came

| Scout | it said | it came | scored |
|---|---|---|---|
| UpScout | up to 10% | 8.0% | 3306 |
| UpScout | 10% to 20% | 12.4% | 3171 |
| UpScout | 20% to 30% | 23.7% | 300 |
| DownScout | up to 10% | 9.7% | 3207 |
| DownScout | 10% to 20% | 19.3% | 3033 |
| DownScout | 20% to 30% | 40.4% | 522 |

## Latest call (2026-12-28T00:45 UTC)

| coin | says up move 4h | says down move 4h | says trend turns up | says trend turns down | flags |
|---|---|---|---|---|---|
| ATOMUSDT | 22% | 20% | 38% | 0% | TURN↑ |
| SEIUSDT | 21% | 20% | 36% | 0% |  |
| XLMUSDT | 21% | 19% | 37% | 0% | TURN↑ |
| TRXUSDT | 20% | 16% | 38% | 0% | TURN↑ |
| ETCUSDT | 20% | 17% | 37% | 0% |  |
| ADAUSDT | 19% | 18% | 35% | 0% |  |
| BNBUSDT | 19% | 19% | 34% | 0% |  |
| APTUSDT | 19% | 15% | 34% | 0% |  |
| OPUSDT | 19% | 15% | 35% | 0% |  |
| ARBUSDT | 19% | 17% | 33% | 0% |  |
| WIFUSDT | 18% | 18% | 33% | 0% |  |
| TIAUSDT | 18% | 16% | 35% | 0% |  |
| FILUSDT | 18% | 16% | 33% | 0% |  |
| NEARUSDT | 18% | 16% | 32% | 0% |  |
| AAVEUSDT | 18% | 17% | 34% | 0% |  |
| XRPUSDT | 18% | 17% | 33% | 0% |  |
| BTCUSDT | 18% | 17% | 33% | 0% |  |
| LINKUSDT | 17% | 18% | 34% | 0% |  |
| INJUSDT | 17% | 17% | 33% | 0% |  |
| BCHUSDT | 17% | 15% | 34% | 0% |  |
| HBARUSDT | 17% | 18% | 32% | 0% |  |
| AVAXUSDT | 16% | 15% | 34% | 0% |  |
| DOGEUSDT | 16% | 15% | 35% | 0% |  |
| UNIUSDT | 16% | 16% | 30% | 0% |  |
| 1000PEPEUSDT | 16% | 15% | 36% | 0% |  |
| DOTUSDT | 16% | 15% | 35% | 0% |  |
| ETHUSDT | 15% | 16% | 31% | 0% |  |
| SUIUSDT | 15% | 15% | 32% | 0% |  |
| SOLUSDT | 15% | 16% | 33% | 0% |  |
| LTCUSDT | 14% | 16% | 30% | 0% |  |
