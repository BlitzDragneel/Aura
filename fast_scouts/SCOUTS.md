# Fast scouts (15-minute candles, 4-hour horizon) — forward record

Updated 2026-12-30 01:01 UTC. Predictions so far: 8561; scored (horizon passed): 8381. Current models trained to 2026-11-03; historical rows may use earlier models. Every prediction is written before its outcome is known. Information only: no bot trades these.


Prospective paper markouts: prospective_fastup_summary.json (separate hashed model cohorts; no real fills).
| Scout | forward AUC | flagged calls | hit rate when flagged | base rate | paper P&L of flags after costs |
|---|---|---|---|---|---|
| UpScout | 0.569 | 208 | 19.7% | 10.5% | -38 bp/trade |
| DownScout | 0.663 | 117 | 42.7% | 16.7% | -15 bp/trade |

Skill is real only if forward AUC stays above 0.55 and flagged hit rates stay above the base rate over hundreds of scored calls (history: UpScout AUC 0.61, DownScout 0.57 in 2025–26).

## What it said, and what came

| Scout | it said | it came | scored |
|---|---|---|---|
| UpScout | up to 10% | 8.0% | 3455 |
| UpScout | 10% to 20% | 11.5% | 4421 |
| UpScout | 20% to 30% | 19.3% | 436 |
| DownScout | up to 10% | 10.2% | 3328 |
| DownScout | 10% to 20% | 18.0% | 4332 |
| DownScout | 20% to 30% | 39.8% | 691 |

## Latest call (2026-12-30T00:45 UTC)

| coin | says up move 4h | says down move 4h | says trend turns up | says trend turns down | flags |
|---|---|---|---|---|---|
| TRXUSDT | 19% | 16% | 35% | 0% |  |
| NEARUSDT | 18% | 21% | 0% | 36% |  |
| WIFUSDT | 17% | 17% | 0% | 31% |  |
| INJUSDT | 13% | 17% | 0% | 35% |  |
| 1000PEPEUSDT | 12% | 13% | 0% | 28% |  |
| XLMUSDT | 12% | 12% | 0% | 26% |  |
| XRPUSDT | 10% | 14% | 0% | 29% |  |
| FILUSDT | 10% | 10% | 0% | 28% |  |
| BNBUSDT | 10% | 13% | 25% | 0% |  |
| ATOMUSDT | 10% | 12% | 0% | 25% |  |
| SUIUSDT | 10% | 15% | 0% | 31% |  |
| SOLUSDT | 10% | 15% | 0% | 31% |  |
| DOTUSDT | 10% | 11% | 0% | 29% |  |
| APTUSDT | 10% | 12% | 0% | 28% |  |
| LTCUSDT | 9% | 14% | 27% | 0% |  |
| SEIUSDT | 9% | 12% | 0% | 26% |  |
| ADAUSDT | 9% | 11% | 0% | 26% |  |
| TIAUSDT | 9% | 10% | 0% | 28% |  |
| AVAXUSDT | 9% | 13% | 26% | 0% |  |
| ETCUSDT | 9% | 13% | 0% | 26% |  |
| BTCUSDT | 8% | 13% | 0% | 28% |  |
| AAVEUSDT | 8% | 10% | 22% | 0% |  |
| ARBUSDT | 8% | 12% | 0% | 29% |  |
| ETHUSDT | 8% | 11% | 0% | 28% |  |
| BCHUSDT | 8% | 10% | 26% | 0% |  |
| HBARUSDT | 8% | 14% | 0% | 26% |  |
| DOGEUSDT | 8% | 11% | 0% | 27% |  |
| OPUSDT | 8% | 9% | 0% | 24% |  |
| UNIUSDT | 8% | 13% | 0% | 31% |  |
| LINKUSDT | 7% | 11% | 0% | 26% |  |
