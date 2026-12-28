# Fast scouts (15-minute candles, 4-hour horizon) — forward record

Updated 2026-12-28 02:01 UTC. Predictions so far: 6971; scored (horizon passed): 6821. Current models trained to 2026-11-03; historical rows may use earlier models. Every prediction is written before its outcome is known. Information only: no bot trades these.


Prospective paper markouts: prospective_fastup_summary.json (separate hashed model cohorts; no real fills).
| Scout | forward AUC | flagged calls | hit rate when flagged | base rate | paper P&L of flags after costs |
|---|---|---|---|---|---|
| UpScout | 0.600 | 129 | 29.5% | 10.8% | -8 bp/trade |
| DownScout | 0.693 | 99 | 40.4% | 16.7% | -34 bp/trade |

Skill is real only if forward AUC stays above 0.55 and flagged hit rates stay above the base rate over hundreds of scored calls (history: UpScout AUC 0.61, DownScout 0.57 in 2025–26).

## What it said, and what came

| Scout | it said | it came | scored |
|---|---|---|---|
| UpScout | up to 10% | 8.0% | 3306 |
| UpScout | 10% to 20% | 12.4% | 3171 |
| UpScout | 20% to 30% | 22.1% | 321 |
| DownScout | up to 10% | 9.7% | 3207 |
| DownScout | 10% to 20% | 19.3% | 3033 |
| DownScout | 20% to 30% | 42.8% | 552 |

## Latest call (2026-12-28T01:45 UTC)

| coin | says up move 4h | says down move 4h | says trend turns up | says trend turns down | flags |
|---|---|---|---|---|---|
| TRXUSDT | 21% | 18% | 35% | 0% |  |
| DOGEUSDT | 19% | 17% | 34% | 0% |  |
| ETCUSDT | 18% | 16% | 33% | 0% |  |
| 1000PEPEUSDT | 18% | 16% | 33% | 0% |  |
| ATOMUSDT | 17% | 19% | 34% | 0% |  |
| BCHUSDT | 17% | 16% | 31% | 0% |  |
| TIAUSDT | 17% | 16% | 32% | 0% |  |
| AVAXUSDT | 17% | 18% | 33% | 0% |  |
| AAVEUSDT | 17% | 14% | 31% | 0% |  |
| OPUSDT | 17% | 18% | 34% | 0% |  |
| ARBUSDT | 17% | 17% | 33% | 0% |  |
| WIFUSDT | 17% | 16% | 32% | 0% |  |
| XLMUSDT | 17% | 17% | 36% | 0% |  |
| BTCUSDT | 17% | 19% | 32% | 0% |  |
| HBARUSDT | 16% | 18% | 31% | 0% |  |
| APTUSDT | 16% | 15% | 32% | 0% |  |
| NEARUSDT | 16% | 15% | 31% | 0% |  |
| XRPUSDT | 16% | 18% | 34% | 0% |  |
| SEIUSDT | 16% | 16% | 34% | 0% |  |
| BNBUSDT | 16% | 19% | 32% | 0% |  |
| SUIUSDT | 16% | 17% | 32% | 0% |  |
| FILUSDT | 16% | 17% | 31% | 0% |  |
| SOLUSDT | 16% | 18% | 32% | 0% |  |
| UNIUSDT | 15% | 15% | 29% | 0% |  |
| INJUSDT | 15% | 18% | 31% | 0% |  |
| DOTUSDT | 15% | 15% | 32% | 0% |  |
| LINKUSDT | 15% | 17% | 32% | 0% |  |
| ADAUSDT | 15% | 16% | 32% | 0% |  |
| ETHUSDT | 15% | 19% | 31% | 0% |  |
| LTCUSDT | 12% | 14% | 29% | 0% |  |
