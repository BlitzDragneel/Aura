# Fast scouts (15-minute candles, 4-hour horizon) — forward record

Updated 2026-12-30 15:01 UTC. Predictions so far: 9041; scored (horizon passed): 8861. Current models trained to 2026-11-03; historical rows may use earlier models. Every prediction is written before its outcome is known. Information only: no bot trades these.


Prospective paper markouts: prospective_fastup_summary.json (separate hashed model cohorts; no real fills).
| Scout | forward AUC | flagged calls | hit rate when flagged | base rate | paper P&L of flags after costs |
|---|---|---|---|---|---|
| UpScout | 0.561 | 209 | 19.6% | 11.2% | -39 bp/trade |
| DownScout | 0.663 | 117 | 42.7% | 15.9% | -15 bp/trade |

Skill is real only if forward AUC stays above 0.55 and flagged hit rates stay above the base rate over hundreds of scored calls (history: UpScout AUC 0.61, DownScout 0.57 in 2025–26).

## What it said, and what came

| Scout | it said | it came | scored |
|---|---|---|---|
| UpScout | up to 10% | 8.8% | 3589 |
| UpScout | 10% to 20% | 12.3% | 4764 |
| UpScout | 20% to 30% | 19.1% | 439 |
| DownScout | up to 10% | 9.9% | 3430 |
| DownScout | 10% to 20% | 16.7% | 4705 |
| DownScout | 20% to 30% | 39.8% | 696 |

## Latest call (2026-12-30T14:45 UTC)

| coin | says up move 4h | says down move 4h | says trend turns up | says trend turns down | flags |
|---|---|---|---|---|---|
| BTCUSDT | 22% | 21% | 0% | 32% |  |
| OPUSDT | 21% | 23% | 0% | 33% |  |
| HBARUSDT | 20% | 21% | 0% | 33% |  |
| TRXUSDT | 19% | 18% | 0% | 31% |  |
| ATOMUSDT | 19% | 18% | 0% | 31% |  |
| ETHUSDT | 19% | 17% | 0% | 31% |  |
| AVAXUSDT | 19% | 18% | 0% | 31% |  |
| 1000PEPEUSDT | 19% | 19% | 0% | 32% |  |
| ADAUSDT | 19% | 17% | 0% | 30% |  |
| XRPUSDT | 18% | 20% | 28% | 0% |  |
| BCHUSDT | 18% | 17% | 0% | 32% |  |
| AAVEUSDT | 17% | 18% | 0% | 32% |  |
| SOLUSDT | 17% | 16% | 0% | 30% |  |
| ETCUSDT | 17% | 16% | 0% | 28% |  |
| BNBUSDT | 17% | 17% | 26% | 0% |  |
| SUIUSDT | 17% | 16% | 0% | 31% |  |
| SEIUSDT | 17% | 14% | 0% | 28% |  |
| DOGEUSDT | 17% | 16% | 0% | 30% |  |
| NEARUSDT | 16% | 18% | 0% | 32% |  |
| UNIUSDT | 16% | 21% | 0% | 33% |  |
| ARBUSDT | 16% | 15% | 0% | 30% |  |
| LTCUSDT | 16% | 15% | 0% | 28% |  |
| LINKUSDT | 16% | 15% | 29% | 0% |  |
| INJUSDT | 16% | 15% | 26% | 0% |  |
| XLMUSDT | 16% | 18% | 0% | 34% |  |
| TIAUSDT | 15% | 14% | 0% | 29% |  |
| FILUSDT | 15% | 12% | 24% | 0% |  |
| DOTUSDT | 15% | 13% | 27% | 0% |  |
| APTUSDT | 15% | 13% | 24% | 0% |  |
| WIFUSDT | 12% | 13% | 25% | 0% |  |
