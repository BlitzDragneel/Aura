# Fast scouts (15-minute candles, 4-hour horizon) — forward record

Updated 2026-12-30 22:01 UTC. Predictions so far: 9281; scored (horizon passed): 9101. Current models trained to 2026-11-03; historical rows may use earlier models. Every prediction is written before its outcome is known. Information only: no bot trades these.


Prospective paper markouts: prospective_fastup_summary.json (separate hashed model cohorts; no real fills).
| Scout | forward AUC | flagged calls | hit rate when flagged | base rate | paper P&L of flags after costs |
|---|---|---|---|---|---|
| UpScout | 0.553 | 210 | 20.0% | 11.1% | -38 bp/trade |
| DownScout | 0.665 | 121 | 41.3% | 16.5% | -18 bp/trade |

Skill is real only if forward AUC stays above 0.55 and flagged hit rates stay above the base rate over hundreds of scored calls (history: UpScout AUC 0.61, DownScout 0.57 in 2025–26).

## What it said, and what came

| Scout | it said | it came | scored |
|---|---|---|---|
| UpScout | up to 10% | 8.8% | 3590 |
| UpScout | 10% to 20% | 12.0% | 4980 |
| UpScout | 20% to 30% | 18.4% | 462 |
| DownScout | up to 10% | 10.0% | 3436 |
| DownScout | 10% to 20% | 17.7% | 4893 |
| DownScout | 20% to 30% | 38.7% | 742 |

## Latest call (2026-12-30T21:45 UTC)

| coin | says up move 4h | says down move 4h | says trend turns up | says trend turns down | flags |
|---|---|---|---|---|---|
| UNIUSDT | 20% | 14% | 0% | 29% |  |
| SUIUSDT | 19% | 13% | 34% | 0% |  |
| BCHUSDT | 19% | 14% | 28% | 0% |  |
| SOLUSDT | 18% | 15% | 0% | 24% |  |
| TRXUSDT | 18% | 12% | 0% | 24% |  |
| BTCUSDT | 18% | 13% | 0% | 25% |  |
| AVAXUSDT | 17% | 12% | 0% | 22% |  |
| APTUSDT | 17% | 13% | 30% | 0% |  |
| DOGEUSDT | 17% | 11% | 28% | 0% |  |
| NEARUSDT | 17% | 12% | 0% | 27% |  |
| HBARUSDT | 17% | 13% | 26% | 0% |  |
| LINKUSDT | 16% | 11% | 0% | 23% |  |
| ADAUSDT | 16% | 12% | 29% | 0% |  |
| ARBUSDT | 16% | 12% | 29% | 0% |  |
| 1000PEPEUSDT | 16% | 11% | 0% | 24% |  |
| XRPUSDT | 15% | 12% | 0% | 22% |  |
| XLMUSDT | 15% | 12% | 28% | 0% |  |
| BNBUSDT | 15% | 13% | 0% | 24% |  |
| TIAUSDT | 15% | 12% | 26% | 0% |  |
| ETCUSDT | 15% | 11% | 26% | 0% |  |
| ETHUSDT | 14% | 11% | 0% | 23% |  |
| SEIUSDT | 14% | 10% | 26% | 0% |  |
| DOTUSDT | 14% | 10% | 25% | 0% |  |
| INJUSDT | 14% | 10% | 0% | 23% |  |
| OPUSDT | 14% | 10% | 0% | 23% |  |
| FILUSDT | 13% | 10% | 0% | 25% |  |
| AAVEUSDT | 13% | 10% | 0% | 22% |  |
| LTCUSDT | 12% | 12% | 0% | 20% |  |
| ATOMUSDT | 12% | 11% | 25% | 0% |  |
| WIFUSDT | 8% | 10% | 20% | 0% |  |
