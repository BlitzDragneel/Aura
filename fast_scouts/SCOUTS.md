# Fast scouts (15-minute candles, 4-hour horizon) — forward record

Updated 2026-12-29 13:01 UTC. Predictions so far: 8141; scored (horizon passed): 7961. Current models trained to 2026-11-03; historical rows may use earlier models. Every prediction is written before its outcome is known. Information only: no bot trades these.


Prospective paper markouts: prospective_fastup_summary.json (separate hashed model cohorts; no real fills).
| Scout | forward AUC | flagged calls | hit rate when flagged | base rate | paper P&L of flags after costs |
|---|---|---|---|---|---|
| UpScout | 0.574 | 207 | 19.8% | 10.8% | -38 bp/trade |
| DownScout | 0.671 | 117 | 42.7% | 17.0% | -15 bp/trade |

Skill is real only if forward AUC stays above 0.55 and flagged hit rates stay above the base rate over hundreds of scored calls (history: UpScout AUC 0.61, DownScout 0.57 in 2025–26).

## What it said, and what came

| Scout | it said | it came | scored |
|---|---|---|---|
| UpScout | up to 10% | 8.1% | 3410 |
| UpScout | 10% to 20% | 12.2% | 4053 |
| UpScout | 20% to 30% | 18.9% | 429 |
| DownScout | up to 10% | 10.3% | 3283 |
| DownScout | 10% to 20% | 18.6% | 3979 |
| DownScout | 20% to 30% | 41.0% | 669 |

## Latest call (2026-12-29T12:45 UTC)

| coin | says up move 4h | says down move 4h | says trend turns up | says trend turns down | flags |
|---|---|---|---|---|---|
| TRXUSDT | 21% | 24% | 0% | 36% |  |
| OPUSDT | 17% | 22% | 0% | 36% |  |
| FILUSDT | 17% | 24% | 0% | 39% | TURN↓ |
| WIFUSDT | 15% | 21% | 0% | 35% |  |
| 1000PEPEUSDT | 15% | 19% | 0% | 33% |  |
| SEIUSDT | 15% | 18% | 32% | 0% |  |
| SUIUSDT | 15% | 19% | 27% | 0% |  |
| XRPUSDT | 15% | 20% | 27% | 0% |  |
| HBARUSDT | 15% | 18% | 28% | 0% |  |
| INJUSDT | 14% | 18% | 29% | 0% |  |
| TIAUSDT | 14% | 18% | 0% | 33% |  |
| NEARUSDT | 14% | 16% | 0% | 33% |  |
| UNIUSDT | 14% | 17% | 28% | 0% |  |
| ADAUSDT | 14% | 19% | 27% | 0% |  |
| AVAXUSDT | 14% | 19% | 29% | 0% |  |
| ETCUSDT | 14% | 21% | 29% | 0% |  |
| BNBUSDT | 14% | 21% | 26% | 0% |  |
| APTUSDT | 14% | 20% | 0% | 32% |  |
| SOLUSDT | 14% | 19% | 26% | 0% |  |
| LTCUSDT | 14% | 18% | 0% | 31% |  |
| XLMUSDT | 14% | 19% | 26% | 0% |  |
| ATOMUSDT | 14% | 21% | 30% | 0% |  |
| DOTUSDT | 13% | 20% | 28% | 0% |  |
| LINKUSDT | 13% | 19% | 27% | 0% |  |
| DOGEUSDT | 13% | 19% | 27% | 0% |  |
| BCHUSDT | 13% | 19% | 28% | 0% |  |
| AAVEUSDT | 13% | 17% | 25% | 0% |  |
| BTCUSDT | 13% | 19% | 25% | 0% |  |
| ARBUSDT | 12% | 19% | 26% | 0% |  |
| ETHUSDT | 12% | 19% | 25% | 0% |  |
