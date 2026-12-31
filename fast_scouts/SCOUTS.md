# Fast scouts (15-minute candles, 4-hour horizon) — forward record

Updated 2026-12-31 15:01 UTC. Predictions so far: 9851; scored (horizon passed): 9671. Current models trained to 2026-11-03; historical rows may use earlier models. Every prediction is written before its outcome is known. Information only: no bot trades these.


Prospective paper markouts: prospective_fastup_summary.json (separate hashed model cohorts; no real fills).
| Scout | forward AUC | flagged calls | hit rate when flagged | base rate | paper P&L of flags after costs |
|---|---|---|---|---|---|
| UpScout | 0.575 | 210 | 20.0% | 12.6% | -38 bp/trade |
| DownScout | 0.663 | 121 | 41.3% | 16.0% | -18 bp/trade |

Skill is real only if forward AUC stays above 0.55 and flagged hit rates stay above the base rate over hundreds of scored calls (history: UpScout AUC 0.61, DownScout 0.57 in 2025–26).

## What it said, and what came

| Scout | it said | it came | scored |
|---|---|---|---|
| UpScout | up to 10% | 8.9% | 3712 |
| UpScout | 10% to 20% | 14.5% | 5415 |
| UpScout | 20% to 30% | 19.4% | 475 |
| DownScout | up to 10% | 10.0% | 3755 |
| DownScout | 10% to 20% | 17.1% | 5143 |
| DownScout | 20% to 30% | 38.8% | 743 |

## Latest call (2026-12-31T14:45 UTC)

| coin | says up move 4h | says down move 4h | says trend turns up | says trend turns down | flags |
|---|---|---|---|---|---|
| SOLUSDT | 19% | 18% | 0% | 29% |  |
| TRXUSDT | 18% | 21% | 0% | 35% |  |
| LTCUSDT | 18% | 16% | 0% | 24% |  |
| ETCUSDT | 18% | 17% | 0% | 28% |  |
| XRPUSDT | 17% | 18% | 29% | 0% |  |
| BTCUSDT | 17% | 15% | 28% | 0% |  |
| ADAUSDT | 17% | 15% | 0% | 32% |  |
| 1000PEPEUSDT | 17% | 18% | 30% | 0% |  |
| BNBUSDT | 17% | 15% | 30% | 0% |  |
| ATOMUSDT | 17% | 13% | 0% | 20% |  |
| ETHUSDT | 16% | 15% | 0% | 24% |  |
| DOGEUSDT | 16% | 15% | 31% | 0% |  |
| XLMUSDT | 16% | 19% | 0% | 32% |  |
| LINKUSDT | 16% | 16% | 0% | 27% |  |
| SUIUSDT | 16% | 16% | 0% | 31% |  |
| APTUSDT | 16% | 17% | 0% | 29% |  |
| AVAXUSDT | 15% | 17% | 0% | 22% |  |
| HBARUSDT | 15% | 18% | 27% | 0% |  |
| FILUSDT | 15% | 17% | 29% | 0% |  |
| INJUSDT | 15% | 14% | 29% | 0% |  |
| TIAUSDT | 14% | 16% | 28% | 0% |  |
| AAVEUSDT | 14% | 14% | 0% | 29% |  |
| DOTUSDT | 14% | 16% | 27% | 0% |  |
| SEIUSDT | 14% | 15% | 30% | 0% |  |
| ARBUSDT | 13% | 16% | 27% | 0% |  |
| BCHUSDT | 13% | 13% | 27% | 0% |  |
| NEARUSDT | 13% | 16% | 25% | 0% |  |
| UNIUSDT | 11% | 14% | 21% | 0% |  |
| OPUSDT | 11% | 16% | 26% | 0% |  |
| WIFUSDT | 10% | 16% | 0% | 31% |  |
