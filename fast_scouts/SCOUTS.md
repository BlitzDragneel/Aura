# Fast scouts (15-minute candles, 4-hour horizon) — forward record

Updated 2026-12-30 11:01 UTC. Predictions so far: 8891; scored (horizon passed): 8741. Current models trained to 2026-11-03; historical rows may use earlier models. Every prediction is written before its outcome is known. Information only: no bot trades these.


Prospective paper markouts: prospective_fastup_summary.json (separate hashed model cohorts; no real fills).
| Scout | forward AUC | flagged calls | hit rate when flagged | base rate | paper P&L of flags after costs |
|---|---|---|---|---|---|
| UpScout | 0.561 | 209 | 19.6% | 11.2% | -39 bp/trade |
| DownScout | 0.663 | 117 | 42.7% | 16.1% | -15 bp/trade |

Skill is real only if forward AUC stays above 0.55 and flagged hit rates stay above the base rate over hundreds of scored calls (history: UpScout AUC 0.61, DownScout 0.57 in 2025–26).

## What it said, and what came

| Scout | it said | it came | scored |
|---|---|---|---|
| UpScout | up to 10% | 8.7% | 3578 |
| UpScout | 10% to 20% | 12.3% | 4655 |
| UpScout | 20% to 30% | 19.1% | 439 |
| DownScout | up to 10% | 10.0% | 3386 |
| DownScout | 10% to 20% | 16.9% | 4631 |
| DownScout | 20% to 30% | 39.9% | 694 |

## Latest call (2026-12-30T10:45 UTC)

| coin | says up move 4h | says down move 4h | says trend turns up | says trend turns down | flags |
|---|---|---|---|---|---|
| OPUSDT | 18% | 24% | 0% | 38% | TURN↓ |
| AVAXUSDT | 13% | 17% | 0% | 34% |  |
| BCHUSDT | 13% | 18% | 0% | 35% |  |
| NEARUSDT | 13% | 22% | 0% | 38% | TURN↓ |
| DOTUSDT | 13% | 18% | 0% | 36% |  |
| BNBUSDT | 13% | 14% | 0% | 31% |  |
| SUIUSDT | 13% | 13% | 0% | 29% |  |
| ETCUSDT | 13% | 19% | 0% | 34% |  |
| ADAUSDT | 13% | 13% | 0% | 29% |  |
| LINKUSDT | 13% | 15% | 0% | 31% |  |
| ETHUSDT | 13% | 16% | 0% | 31% |  |
| SOLUSDT | 13% | 18% | 0% | 32% |  |
| BTCUSDT | 13% | 16% | 0% | 30% |  |
| APTUSDT | 12% | 17% | 0% | 33% |  |
| SEIUSDT | 12% | 18% | 0% | 34% |  |
| DOGEUSDT | 12% | 16% | 0% | 32% |  |
| 1000PEPEUSDT | 12% | 16% | 0% | 31% |  |
| HBARUSDT | 12% | 15% | 0% | 29% |  |
| FILUSDT | 12% | 13% | 0% | 30% |  |
| INJUSDT | 12% | 13% | 0% | 30% |  |
| ATOMUSDT | 12% | 12% | 0% | 26% |  |
| TIAUSDT | 12% | 16% | 0% | 30% |  |
| XRPUSDT | 11% | 14% | 0% | 28% |  |
| LTCUSDT | 11% | 14% | 0% | 30% |  |
| ARBUSDT | 11% | 16% | 0% | 32% |  |
| XLMUSDT | 11% | 17% | 0% | 28% |  |
| WIFUSDT | 11% | 15% | 0% | 25% |  |
| TRXUSDT | 10% | 11% | 25% | 0% |  |
| AAVEUSDT | 10% | 14% | 0% | 31% |  |
| UNIUSDT | 10% | 12% | 0% | 27% |  |
