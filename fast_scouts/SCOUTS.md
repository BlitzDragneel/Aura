# Fast scouts (15-minute candles, 4-hour horizon) — forward record

Updated 2026-12-30 23:01 UTC. Predictions so far: 9311; scored (horizon passed): 9161. Current models trained to 2026-11-03; historical rows may use earlier models. Every prediction is written before its outcome is known. Information only: no bot trades these.


Prospective paper markouts: prospective_fastup_summary.json (separate hashed model cohorts; no real fills).
| Scout | forward AUC | flagged calls | hit rate when flagged | base rate | paper P&L of flags after costs |
|---|---|---|---|---|---|
| UpScout | 0.561 | 210 | 20.0% | 11.6% | -38 bp/trade |
| DownScout | 0.665 | 121 | 41.3% | 16.4% | -18 bp/trade |

Skill is real only if forward AUC stays above 0.55 and flagged hit rates stay above the base rate over hundreds of scored calls (history: UpScout AUC 0.61, DownScout 0.57 in 2025–26).

## What it said, and what came

| Scout | it said | it came | scored |
|---|---|---|---|
| UpScout | up to 10% | 8.8% | 3592 |
| UpScout | 10% to 20% | 12.9% | 5038 |
| UpScout | 20% to 30% | 18.4% | 462 |
| DownScout | up to 10% | 9.9% | 3443 |
| DownScout | 10% to 20% | 17.5% | 4946 |
| DownScout | 20% to 30% | 38.7% | 742 |

## Latest call (2026-12-30T22:45 UTC)

| coin | says up move 4h | says down move 4h | says trend turns up | says trend turns down | flags |
|---|---|---|---|---|---|
| BTCUSDT | 19% | 11% | 0% | 26% |  |
| BCHUSDT | 18% | 13% | 0% | 29% |  |
| NEARUSDT | 17% | 11% | 0% | 28% |  |
| SUIUSDT | 16% | 12% | 0% | 28% |  |
| BNBUSDT | 16% | 11% | 0% | 26% |  |
| OPUSDT | 16% | 12% | 0% | 28% |  |
| AVAXUSDT | 16% | 10% | 0% | 26% |  |
| ETHUSDT | 16% | 11% | 0% | 28% |  |
| HBARUSDT | 16% | 11% | 0% | 26% |  |
| TRXUSDT | 15% | 11% | 0% | 27% |  |
| INJUSDT | 15% | 11% | 0% | 28% |  |
| UNIUSDT | 15% | 11% | 0% | 27% |  |
| APTUSDT | 15% | 12% | 0% | 28% |  |
| 1000PEPEUSDT | 15% | 10% | 0% | 27% |  |
| ETCUSDT | 14% | 10% | 0% | 26% |  |
| ARBUSDT | 14% | 10% | 0% | 25% |  |
| DOGEUSDT | 13% | 9% | 0% | 25% |  |
| LTCUSDT | 13% | 11% | 0% | 27% |  |
| SOLUSDT | 13% | 10% | 0% | 25% |  |
| LINKUSDT | 13% | 9% | 0% | 25% |  |
| ADAUSDT | 13% | 10% | 0% | 25% |  |
| XRPUSDT | 13% | 10% | 0% | 25% |  |
| ATOMUSDT | 13% | 10% | 0% | 25% |  |
| XLMUSDT | 12% | 12% | 0% | 25% |  |
| SEIUSDT | 12% | 9% | 0% | 26% |  |
| DOTUSDT | 12% | 10% | 0% | 26% |  |
| AAVEUSDT | 11% | 8% | 0% | 24% |  |
| TIAUSDT | 11% | 10% | 0% | 26% |  |
| FILUSDT | 10% | 9% | 0% | 26% |  |
| WIFUSDT | 8% | 9% | 0% | 24% |  |
