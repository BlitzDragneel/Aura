# Fast scouts (15-minute candles, 4-hour horizon) — forward record

Updated 2027-01-01 12:01 UTC. Predictions so far: 10571; scored (horizon passed): 10391. Current models trained to 2026-11-03; historical rows may use earlier models. Every prediction is written before its outcome is known. Information only: no bot trades these.


Prospective paper markouts: prospective_fastup_summary.json (separate hashed model cohorts; no real fills).
| Scout | forward AUC | flagged calls | hit rate when flagged | base rate | paper P&L of flags after costs |
|---|---|---|---|---|---|
| UpScout | 0.578 | 210 | 20.0% | 12.0% | -38 bp/trade |
| DownScout | 0.685 | 122 | 41.0% | 16.3% | -18 bp/trade |

Skill is real only if forward AUC stays above 0.55 and flagged hit rates stay above the base rate over hundreds of scored calls (history: UpScout AUC 0.61, DownScout 0.57 in 2025–26).

## What it said, and what came

| Scout | it said | it came | scored |
|---|---|---|---|
| UpScout | up to 10% | 8.6% | 4165 |
| UpScout | 10% to 20% | 13.8% | 5681 |
| UpScout | 20% to 30% | 19.3% | 476 |
| DownScout | up to 10% | 9.0% | 4190 |
| DownScout | 10% to 20% | 18.7% | 5406 |
| DownScout | 20% to 30% | 39.7% | 765 |

## Latest call (2027-01-01T11:45 UTC)

| coin | says up move 4h | says down move 4h | says trend turns up | says trend turns down | flags |
|---|---|---|---|---|---|
| TRXUSDT | 27% | 24% | 0% | 36% | UP |
| TIAUSDT | 21% | 25% | 0% | 36% |  |
| FILUSDT | 21% | 22% | 0% | 32% |  |
| ETHUSDT | 20% | 19% | 0% | 28% |  |
| ADAUSDT | 20% | 20% | 0% | 33% |  |
| SEIUSDT | 20% | 19% | 0% | 31% |  |
| AAVEUSDT | 18% | 19% | 0% | 34% |  |
| DOTUSDT | 18% | 20% | 0% | 32% |  |
| UNIUSDT | 18% | 17% | 0% | 32% |  |
| SOLUSDT | 18% | 18% | 0% | 29% |  |
| APTUSDT | 17% | 21% | 0% | 35% |  |
| OPUSDT | 17% | 18% | 0% | 32% |  |
| NEARUSDT | 17% | 21% | 0% | 35% |  |
| ETCUSDT | 17% | 17% | 0% | 27% |  |
| WIFUSDT | 17% | 21% | 0% | 36% |  |
| INJUSDT | 16% | 19% | 0% | 31% |  |
| 1000PEPEUSDT | 16% | 19% | 30% | 0% |  |
| LINKUSDT | 16% | 18% | 0% | 29% |  |
| DOGEUSDT | 14% | 16% | 0% | 26% |  |
| AVAXUSDT | 14% | 16% | 0% | 27% |  |
| BCHUSDT | 14% | 14% | 0% | 26% |  |
| ARBUSDT | 14% | 22% | 0% | 36% |  |
| XRPUSDT | 14% | 15% | 0% | 26% |  |
| HBARUSDT | 14% | 16% | 0% | 30% |  |
| LTCUSDT | 14% | 16% | 0% | 26% |  |
| SUIUSDT | 13% | 14% | 0% | 26% |  |
| XLMUSDT | 13% | 16% | 0% | 28% |  |
| BNBUSDT | 12% | 11% | 0% | 24% |  |
| ATOMUSDT | 11% | 10% | 0% | 22% |  |
| BTCUSDT | 10% | 9% | 0% | 21% |  |
