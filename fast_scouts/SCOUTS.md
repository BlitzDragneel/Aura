# Fast scouts (15-minute candles, 4-hour horizon) — forward record

Updated 2026-12-30 11:20 UTC. Predictions so far: 8921; scored (horizon passed): 8741. Current models trained to 2026-11-03; historical rows may use earlier models. Every prediction is written before its outcome is known. Information only: no bot trades these.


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

## Latest call (2026-12-30T11:00 UTC)

| coin | says up move 4h | says down move 4h | says trend turns up | says trend turns down | flags |
|---|---|---|---|---|---|
| OPUSDT | 25% | 28% | 0% | 40% | UP DOWN TURN↓ |
| BCHUSDT | 20% | 21% | 0% | 36% |  |
| NEARUSDT | 20% | 27% | 0% | 39% | DOWN TURN↓ |
| ETHUSDT | 20% | 20% | 0% | 31% |  |
| AVAXUSDT | 20% | 20% | 0% | 33% |  |
| BTCUSDT | 19% | 20% | 0% | 34% |  |
| SEIUSDT | 19% | 21% | 0% | 34% |  |
| DOTUSDT | 19% | 21% | 0% | 37% |  |
| FILUSDT | 19% | 21% | 0% | 34% |  |
| ADAUSDT | 19% | 19% | 0% | 32% |  |
| ATOMUSDT | 19% | 19% | 0% | 33% |  |
| BNBUSDT | 18% | 20% | 0% | 34% |  |
| SUIUSDT | 18% | 20% | 0% | 33% |  |
| 1000PEPEUSDT | 18% | 18% | 0% | 29% |  |
| INJUSDT | 18% | 18% | 0% | 32% |  |
| SOLUSDT | 18% | 21% | 0% | 35% |  |
| TIAUSDT | 18% | 21% | 0% | 33% |  |
| ARBUSDT | 18% | 20% | 0% | 34% |  |
| HBARUSDT | 18% | 22% | 0% | 35% |  |
| LINKUSDT | 18% | 20% | 0% | 33% |  |
| DOGEUSDT | 17% | 19% | 0% | 33% |  |
| ETCUSDT | 17% | 21% | 0% | 34% |  |
| APTUSDT | 17% | 17% | 0% | 31% |  |
| XRPUSDT | 17% | 19% | 0% | 34% |  |
| XLMUSDT | 17% | 21% | 0% | 34% |  |
| LTCUSDT | 16% | 21% | 0% | 35% |  |
| AAVEUSDT | 15% | 20% | 0% | 36% |  |
| UNIUSDT | 14% | 18% | 0% | 32% |  |
| TRXUSDT | 14% | 14% | 28% | 0% |  |
| WIFUSDT | 14% | 17% | 30% | 0% |  |
