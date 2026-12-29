# Fast scouts (15-minute candles, 4-hour horizon) — forward record

Updated 2026-12-29 00:01 UTC. Predictions so far: 7691; scored (horizon passed): 7511. Current models trained to 2026-11-03; historical rows may use earlier models. Every prediction is written before its outcome is known. Information only: no bot trades these.


Prospective paper markouts: prospective_fastup_summary.json (separate hashed model cohorts; no real fills).
| Scout | forward AUC | flagged calls | hit rate when flagged | base rate | paper P&L of flags after costs |
|---|---|---|---|---|---|
| UpScout | 0.570 | 206 | 19.9% | 10.4% | -39 bp/trade |
| DownScout | 0.683 | 117 | 42.7% | 17.2% | -15 bp/trade |

Skill is real only if forward AUC stays above 0.55 and flagged hit rates stay above the base rate over hundreds of scored calls (history: UpScout AUC 0.61, DownScout 0.57 in 2025–26).

## What it said, and what came

| Scout | it said | it came | scored |
|---|---|---|---|
| UpScout | up to 10% | 8.2% | 3324 |
| UpScout | 10% to 20% | 11.2% | 3694 |
| UpScout | 20% to 30% | 19.1% | 424 |
| DownScout | up to 10% | 9.7% | 3208 |
| DownScout | 10% to 20% | 19.4% | 3605 |
| DownScout | 20% to 30% | 41.0% | 668 |

## Latest call (2026-12-28T23:45 UTC)

| coin | says up move 4h | says down move 4h | says trend turns up | says trend turns down | flags |
|---|---|---|---|---|---|
| AAVEUSDT | 24% | 21% | 0% | 33% | UP |
| UNIUSDT | 19% | 19% | 0% | 33% |  |
| TIAUSDT | 19% | 17% | 0% | 31% |  |
| ETHUSDT | 18% | 15% | 0% | 27% |  |
| NEARUSDT | 18% | 17% | 0% | 29% |  |
| BCHUSDT | 18% | 17% | 0% | 28% |  |
| SOLUSDT | 17% | 16% | 0% | 28% |  |
| LINKUSDT | 17% | 18% | 0% | 28% |  |
| DOTUSDT | 17% | 19% | 0% | 28% |  |
| ARBUSDT | 16% | 17% | 0% | 28% |  |
| SUIUSDT | 16% | 16% | 0% | 27% |  |
| APTUSDT | 16% | 17% | 0% | 29% |  |
| ETCUSDT | 15% | 19% | 0% | 28% |  |
| INJUSDT | 15% | 16% | 0% | 28% |  |
| AVAXUSDT | 15% | 16% | 0% | 28% |  |
| ATOMUSDT | 15% | 16% | 0% | 27% |  |
| BNBUSDT | 15% | 15% | 0% | 28% |  |
| BTCUSDT | 15% | 14% | 0% | 25% |  |
| HBARUSDT | 15% | 16% | 0% | 29% |  |
| DOGEUSDT | 14% | 15% | 0% | 27% |  |
| TRXUSDT | 14% | 16% | 0% | 27% |  |
| OPUSDT | 14% | 16% | 0% | 30% |  |
| WIFUSDT | 14% | 15% | 0% | 28% |  |
| FILUSDT | 14% | 14% | 0% | 28% |  |
| ADAUSDT | 14% | 16% | 0% | 27% |  |
| SEIUSDT | 14% | 16% | 0% | 27% |  |
| XLMUSDT | 13% | 14% | 0% | 26% |  |
| XRPUSDT | 13% | 15% | 0% | 27% |  |
| LTCUSDT | 11% | 16% | 0% | 30% |  |
| 1000PEPEUSDT | 11% | 16% | 0% | 30% |  |
