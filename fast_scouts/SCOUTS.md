# Fast scouts (15-minute candles, 4-hour horizon) — forward record

Updated 2026-12-30 06:01 UTC. Predictions so far: 8741; scored (horizon passed): 8561. Current models trained to 2026-11-03; historical rows may use earlier models. Every prediction is written before its outcome is known. Information only: no bot trades these.


Prospective paper markouts: prospective_fastup_summary.json (separate hashed model cohorts; no real fills).
| Scout | forward AUC | flagged calls | hit rate when flagged | base rate | paper P&L of flags after costs |
|---|---|---|---|---|---|
| UpScout | 0.566 | 209 | 19.6% | 10.5% | -39 bp/trade |
| DownScout | 0.663 | 117 | 42.7% | 16.4% | -15 bp/trade |

Skill is real only if forward AUC stays above 0.55 and flagged hit rates stay above the base rate over hundreds of scored calls (history: UpScout AUC 0.61, DownScout 0.57 in 2025–26).

## What it said, and what came

| Scout | it said | it came | scored |
|---|---|---|---|
| UpScout | up to 10% | 8.3% | 3538 |
| UpScout | 10% to 20% | 11.3% | 4515 |
| UpScout | 20% to 30% | 19.1% | 439 |
| DownScout | up to 10% | 10.1% | 3350 |
| DownScout | 10% to 20% | 17.5% | 4487 |
| DownScout | 20% to 30% | 39.9% | 694 |

## Latest call (2026-12-30T05:45 UTC)

| coin | says up move 4h | says down move 4h | says trend turns up | says trend turns down | flags |
|---|---|---|---|---|---|
| WIFUSDT | 16% | 17% | 0% | 32% |  |
| SOLUSDT | 16% | 14% | 0% | 27% |  |
| BNBUSDT | 15% | 13% | 0% | 28% |  |
| DOTUSDT | 15% | 13% | 0% | 28% |  |
| TIAUSDT | 15% | 15% | 0% | 30% |  |
| BCHUSDT | 15% | 14% | 0% | 27% |  |
| ETHUSDT | 15% | 12% | 0% | 28% |  |
| 1000PEPEUSDT | 14% | 11% | 0% | 28% |  |
| BTCUSDT | 14% | 11% | 0% | 24% |  |
| INJUSDT | 14% | 13% | 0% | 29% |  |
| SUIUSDT | 14% | 11% | 0% | 26% |  |
| DOGEUSDT | 13% | 11% | 0% | 25% |  |
| NEARUSDT | 13% | 14% | 35% | 0% |  |
| APTUSDT | 13% | 10% | 0% | 26% |  |
| ADAUSDT | 13% | 10% | 0% | 24% |  |
| XRPUSDT | 13% | 11% | 0% | 25% |  |
| AVAXUSDT | 13% | 11% | 0% | 25% |  |
| ETCUSDT | 13% | 11% | 0% | 26% |  |
| LINKUSDT | 13% | 12% | 0% | 27% |  |
| SEIUSDT | 12% | 11% | 0% | 26% |  |
| XLMUSDT | 12% | 9% | 0% | 24% |  |
| FILUSDT | 12% | 10% | 0% | 26% |  |
| ATOMUSDT | 12% | 9% | 0% | 23% |  |
| OPUSDT | 12% | 9% | 0% | 22% |  |
| UNIUSDT | 11% | 12% | 0% | 28% |  |
| AAVEUSDT | 11% | 12% | 0% | 27% |  |
| HBARUSDT | 11% | 10% | 0% | 23% |  |
| ARBUSDT | 11% | 11% | 0% | 24% |  |
| LTCUSDT | 11% | 10% | 0% | 25% |  |
| TRXUSDT | 10% | 9% | 23% | 0% |  |
