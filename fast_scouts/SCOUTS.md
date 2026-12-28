# Fast scouts (15-minute candles, 4-hour horizon) — forward record

Updated 2026-12-28 23:01 UTC. Predictions so far: 7661; scored (horizon passed): 7481. Current models trained to 2026-11-03; historical rows may use earlier models. Every prediction is written before its outcome is known. Information only: no bot trades these.


Prospective paper markouts: prospective_fastup_summary.json (separate hashed model cohorts; no real fills).
| Scout | forward AUC | flagged calls | hit rate when flagged | base rate | paper P&L of flags after costs |
|---|---|---|---|---|---|
| UpScout | 0.571 | 206 | 19.9% | 10.1% | -39 bp/trade |
| DownScout | 0.684 | 117 | 42.7% | 17.2% | -15 bp/trade |

Skill is real only if forward AUC stays above 0.55 and flagged hit rates stay above the base rate over hundreds of scored calls (history: UpScout AUC 0.61, DownScout 0.57 in 2025–26).

## What it said, and what came

| Scout | it said | it came | scored |
|---|---|---|---|
| UpScout | up to 10% | 7.9% | 3312 |
| UpScout | 10% to 20% | 10.9% | 3677 |
| UpScout | 20% to 30% | 19.1% | 423 |
| DownScout | up to 10% | 9.7% | 3208 |
| DownScout | 10% to 20% | 19.6% | 3575 |
| DownScout | 20% to 30% | 41.0% | 668 |

## Latest call (2026-12-28T22:45 UTC)

| coin | says up move 4h | says down move 4h | says trend turns up | says trend turns down | flags |
|---|---|---|---|---|---|
| TRXUSDT | 19% | 15% | 0% | 27% |  |
| DOGEUSDT | 17% | 15% | 28% | 0% |  |
| ETCUSDT | 16% | 14% | 0% | 28% |  |
| APTUSDT | 15% | 13% | 0% | 26% |  |
| DOTUSDT | 15% | 14% | 0% | 26% |  |
| SEIUSDT | 14% | 14% | 0% | 27% |  |
| ARBUSDT | 14% | 13% | 0% | 25% |  |
| AAVEUSDT | 14% | 13% | 0% | 26% |  |
| BNBUSDT | 13% | 14% | 0% | 26% |  |
| SUIUSDT | 13% | 13% | 0% | 24% |  |
| ETHUSDT | 13% | 13% | 0% | 25% |  |
| SOLUSDT | 13% | 14% | 0% | 26% |  |
| XRPUSDT | 13% | 13% | 0% | 26% |  |
| AVAXUSDT | 13% | 14% | 0% | 26% |  |
| XLMUSDT | 13% | 13% | 0% | 25% |  |
| BCHUSDT | 13% | 14% | 27% | 0% |  |
| ADAUSDT | 13% | 14% | 0% | 26% |  |
| HBARUSDT | 13% | 14% | 0% | 26% |  |
| TIAUSDT | 13% | 13% | 0% | 26% |  |
| OPUSDT | 13% | 13% | 0% | 27% |  |
| ATOMUSDT | 12% | 14% | 27% | 0% |  |
| FILUSDT | 12% | 13% | 0% | 25% |  |
| LINKUSDT | 12% | 13% | 0% | 25% |  |
| NEARUSDT | 12% | 12% | 0% | 26% |  |
| UNIUSDT | 12% | 12% | 0% | 26% |  |
| BTCUSDT | 12% | 12% | 0% | 24% |  |
| 1000PEPEUSDT | 11% | 13% | 0% | 26% |  |
| WIFUSDT | 11% | 12% | 0% | 24% |  |
| INJUSDT | 11% | 11% | 0% | 26% |  |
| LTCUSDT | 11% | 13% | 0% | 27% |  |
