# Fast scouts (15-minute candles, 4-hour horizon) — forward record

Updated 2026-12-29 02:18 UTC. Predictions so far: 7781; scored (horizon passed): 7571. Current models trained to 2026-11-03; historical rows may use earlier models. Every prediction is written before its outcome is known. Information only: no bot trades these.


Prospective paper markouts: prospective_fastup_summary.json (separate hashed model cohorts; no real fills).
| Scout | forward AUC | flagged calls | hit rate when flagged | base rate | paper P&L of flags after costs |
|---|---|---|---|---|---|
| UpScout | 0.571 | 206 | 19.9% | 10.6% | -39 bp/trade |
| DownScout | 0.682 | 117 | 42.7% | 17.0% | -15 bp/trade |

Skill is real only if forward AUC stays above 0.55 and flagged hit rates stay above the base rate over hundreds of scored calls (history: UpScout AUC 0.61, DownScout 0.57 in 2025–26).

## What it said, and what came

| Scout | it said | it came | scored |
|---|---|---|---|
| UpScout | up to 10% | 8.3% | 3331 |
| UpScout | 10% to 20% | 11.7% | 3745 |
| UpScout | 20% to 30% | 19.0% | 426 |
| DownScout | up to 10% | 9.7% | 3208 |
| DownScout | 10% to 20% | 19.1% | 3665 |
| DownScout | 20% to 30% | 41.0% | 668 |

## Latest call (2026-12-29T02:00 UTC)

| coin | says up move 4h | says down move 4h | says trend turns up | says trend turns down | flags |
|---|---|---|---|---|---|
| TRXUSDT | 17% | 12% | 24% | 0% |  |
| BCHUSDT | 17% | 16% | 0% | 29% |  |
| XLMUSDT | 17% | 16% | 0% | 28% |  |
| AVAXUSDT | 15% | 15% | 0% | 28% |  |
| AAVEUSDT | 15% | 14% | 0% | 31% |  |
| ARBUSDT | 15% | 13% | 0% | 26% |  |
| DOTUSDT | 15% | 13% | 0% | 30% |  |
| ETCUSDT | 14% | 13% | 0% | 26% |  |
| BTCUSDT | 14% | 13% | 0% | 28% |  |
| LTCUSDT | 14% | 12% | 0% | 26% |  |
| ETHUSDT | 14% | 12% | 0% | 26% |  |
| OPUSDT | 14% | 12% | 0% | 26% |  |
| XRPUSDT | 14% | 13% | 0% | 27% |  |
| DOGEUSDT | 13% | 13% | 0% | 28% |  |
| SUIUSDT | 13% | 11% | 0% | 26% |  |
| UNIUSDT | 13% | 12% | 0% | 29% |  |
| LINKUSDT | 13% | 12% | 0% | 25% |  |
| APTUSDT | 13% | 12% | 0% | 25% |  |
| TIAUSDT | 13% | 12% | 0% | 25% |  |
| FILUSDT | 13% | 12% | 0% | 27% |  |
| SEIUSDT | 13% | 13% | 0% | 26% |  |
| HBARUSDT | 13% | 11% | 0% | 24% |  |
| ADAUSDT | 13% | 12% | 0% | 26% |  |
| ATOMUSDT | 12% | 12% | 0% | 25% |  |
| SOLUSDT | 12% | 11% | 0% | 27% |  |
| NEARUSDT | 12% | 11% | 0% | 25% |  |
| INJUSDT | 12% | 12% | 0% | 26% |  |
| WIFUSDT | 11% | 12% | 0% | 26% |  |
| BNBUSDT | 11% | 11% | 0% | 23% |  |
| 1000PEPEUSDT | 9% | 11% | 0% | 24% |  |
