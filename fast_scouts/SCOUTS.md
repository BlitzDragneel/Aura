# Fast scouts (15-minute candles, 4-hour horizon) — forward record

Updated 2027-01-01 15:01 UTC. Predictions so far: 10661; scored (horizon passed): 10511. Current models trained to 2026-11-03; historical rows may use earlier models. Every prediction is written before its outcome is known. Information only: no bot trades these.


Prospective paper markouts: prospective_fastup_summary.json (separate hashed model cohorts; no real fills).
| Scout | forward AUC | flagged calls | hit rate when flagged | base rate | paper P&L of flags after costs |
|---|---|---|---|---|---|
| UpScout | 0.573 | 211 | 19.9% | 12.1% | -38 bp/trade |
| DownScout | 0.687 | 122 | 41.0% | 16.1% | -18 bp/trade |

Skill is real only if forward AUC stays above 0.55 and flagged hit rates stay above the base rate over hundreds of scored calls (history: UpScout AUC 0.61, DownScout 0.57 in 2025–26).

## What it said, and what came

| Scout | it said | it came | scored |
|---|---|---|---|
| UpScout | up to 10% | 9.0% | 4240 |
| UpScout | 10% to 20% | 13.9% | 5723 |
| UpScout | 20% to 30% | 19.2% | 479 |
| DownScout | up to 10% | 8.9% | 4262 |
| DownScout | 10% to 20% | 18.6% | 5452 |
| DownScout | 20% to 30% | 39.6% | 767 |

## Latest call (2027-01-01T14:45 UTC)

| coin | says up move 4h | says down move 4h | says trend turns up | says trend turns down | flags |
|---|---|---|---|---|---|
| TRXUSDT | 31% | 23% | 0% | 37% | UP |
| WIFUSDT | 21% | 19% | 0% | 32% |  |
| OPUSDT | 20% | 16% | 31% | 0% |  |
| ETHUSDT | 20% | 14% | 32% | 0% |  |
| AAVEUSDT | 20% | 15% | 0% | 25% |  |
| UNIUSDT | 19% | 14% | 0% | 30% |  |
| ADAUSDT | 19% | 18% | 0% | 30% |  |
| AVAXUSDT | 19% | 14% | 0% | 30% |  |
| SOLUSDT | 19% | 14% | 31% | 0% |  |
| INJUSDT | 19% | 16% | 0% | 32% |  |
| NEARUSDT | 18% | 18% | 0% | 30% |  |
| ETCUSDT | 18% | 12% | 30% | 0% |  |
| DOGEUSDT | 18% | 15% | 31% | 0% |  |
| DOTUSDT | 18% | 12% | 0% | 27% |  |
| TIAUSDT | 18% | 17% | 32% | 0% |  |
| APTUSDT | 18% | 17% | 32% | 0% |  |
| 1000PEPEUSDT | 17% | 18% | 31% | 0% |  |
| SUIUSDT | 17% | 13% | 0% | 27% |  |
| XRPUSDT | 17% | 14% | 28% | 0% |  |
| XLMUSDT | 17% | 14% | 0% | 26% |  |
| LINKUSDT | 17% | 13% | 32% | 0% |  |
| BNBUSDT | 16% | 15% | 28% | 0% |  |
| LTCUSDT | 16% | 16% | 30% | 0% |  |
| BTCUSDT | 16% | 14% | 28% | 0% |  |
| HBARUSDT | 16% | 12% | 0% | 26% |  |
| SEIUSDT | 16% | 12% | 0% | 24% |  |
| BCHUSDT | 16% | 14% | 30% | 0% |  |
| ARBUSDT | 16% | 16% | 31% | 0% |  |
| FILUSDT | 14% | 12% | 27% | 0% |  |
| ATOMUSDT | 13% | 11% | 27% | 0% |  |
