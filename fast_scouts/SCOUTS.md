# Fast scouts (15-minute candles, 4-hour horizon) — forward record

Updated 2027-01-01 18:05 UTC. Predictions so far: 10751; scored (horizon passed): 10601. Current models trained to 2026-11-03; historical rows may use earlier models. Every prediction is written before its outcome is known. Information only: no bot trades these.


Prospective paper markouts: prospective_fastup_summary.json (separate hashed model cohorts; no real fills).
| Scout | forward AUC | flagged calls | hit rate when flagged | base rate | paper P&L of flags after costs |
|---|---|---|---|---|---|
| UpScout | 0.569 | 214 | 19.6% | 12.1% | -38 bp/trade |
| DownScout | 0.684 | 123 | 41.5% | 16.1% | -15 bp/trade |

Skill is real only if forward AUC stays above 0.55 and flagged hit rates stay above the base rate over hundreds of scored calls (history: UpScout AUC 0.61, DownScout 0.57 in 2025–26).

## What it said, and what came

| Scout | it said | it came | scored |
|---|---|---|---|
| UpScout | up to 10% | 9.0% | 4240 |
| UpScout | 10% to 20% | 13.7% | 5797 |
| UpScout | 20% to 30% | 18.6% | 495 |
| DownScout | up to 10% | 8.9% | 4265 |
| DownScout | 10% to 20% | 18.4% | 5516 |
| DownScout | 20% to 30% | 39.0% | 790 |

## Latest call (2027-01-01T17:45 UTC)

| coin | says up move 4h | says down move 4h | says trend turns up | says trend turns down | flags |
|---|---|---|---|---|---|
| WIFUSDT | 17% | 13% | 0% | 24% |  |
| OPUSDT | 17% | 11% | 0% | 27% |  |
| INJUSDT | 16% | 13% | 0% | 22% |  |
| AAVEUSDT | 15% | 10% | 0% | 21% |  |
| ARBUSDT | 15% | 12% | 31% | 0% |  |
| TRXUSDT | 15% | 11% | 33% | 0% |  |
| LTCUSDT | 14% | 10% | 0% | 21% |  |
| NEARUSDT | 14% | 10% | 0% | 24% |  |
| ETCUSDT | 14% | 10% | 0% | 21% |  |
| ADAUSDT | 13% | 10% | 29% | 0% |  |
| UNIUSDT | 13% | 11% | 25% | 0% |  |
| APTUSDT | 13% | 9% | 31% | 0% |  |
| SOLUSDT | 12% | 9% | 0% | 19% |  |
| DOTUSDT | 12% | 9% | 31% | 0% |  |
| TIAUSDT | 12% | 9% | 32% | 0% |  |
| ETHUSDT | 12% | 9% | 0% | 19% |  |
| LINKUSDT | 12% | 9% | 0% | 19% |  |
| SEIUSDT | 12% | 8% | 31% | 0% |  |
| AVAXUSDT | 12% | 9% | 0% | 19% |  |
| FILUSDT | 12% | 9% | 30% | 0% |  |
| XRPUSDT | 12% | 9% | 0% | 19% |  |
| SUIUSDT | 12% | 8% | 0% | 19% |  |
| DOGEUSDT | 11% | 10% | 27% | 0% |  |
| HBARUSDT | 11% | 8% | 0% | 18% |  |
| BTCUSDT | 11% | 9% | 28% | 0% |  |
| 1000PEPEUSDT | 10% | 11% | 22% | 0% |  |
| ATOMUSDT | 10% | 8% | 26% | 0% |  |
| BNBUSDT | 10% | 9% | 0% | 19% |  |
| XLMUSDT | 10% | 8% | 0% | 18% |  |
| BCHUSDT | 10% | 8% | 0% | 18% |  |
