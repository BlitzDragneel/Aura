# Fast scouts (15-minute candles, 4-hour horizon) — forward record

Updated 2026-12-31 00:08 UTC. Predictions so far: 9341; scored (horizon passed): 9191. Current models trained to 2026-11-03; historical rows may use earlier models. Every prediction is written before its outcome is known. Information only: no bot trades these.


Prospective paper markouts: prospective_fastup_summary.json (separate hashed model cohorts; no real fills).
| Scout | forward AUC | flagged calls | hit rate when flagged | base rate | paper P&L of flags after costs |
|---|---|---|---|---|---|
| UpScout | 0.560 | 210 | 20.0% | 11.8% | -38 bp/trade |
| DownScout | 0.665 | 121 | 41.3% | 16.3% | -18 bp/trade |

Skill is real only if forward AUC stays above 0.55 and flagged hit rates stay above the base rate over hundreds of scored calls (history: UpScout AUC 0.61, DownScout 0.57 in 2025–26).

## What it said, and what came

| Scout | it said | it came | scored |
|---|---|---|---|
| UpScout | up to 10% | 8.9% | 3597 |
| UpScout | 10% to 20% | 13.3% | 5061 |
| UpScout | 20% to 30% | 18.3% | 464 |
| DownScout | up to 10% | 9.9% | 3449 |
| DownScout | 10% to 20% | 17.5% | 4970 |
| DownScout | 20% to 30% | 38.7% | 742 |

## Latest call (2026-12-30T23:45 UTC)

| coin | says up move 4h | says down move 4h | says trend turns up | says trend turns down | flags |
|---|---|---|---|---|---|
| 1000PEPEUSDT | 23% | 11% | 0% | 25% |  |
| AVAXUSDT | 22% | 10% | 0% | 25% |  |
| BTCUSDT | 22% | 10% | 0% | 25% |  |
| LINKUSDT | 22% | 12% | 0% | 25% |  |
| BNBUSDT | 22% | 11% | 0% | 23% |  |
| ETHUSDT | 21% | 11% | 0% | 26% |  |
| SUIUSDT | 21% | 12% | 0% | 27% |  |
| SOLUSDT | 21% | 10% | 0% | 25% |  |
| ADAUSDT | 20% | 10% | 0% | 25% |  |
| DOGEUSDT | 19% | 11% | 0% | 25% |  |
| ATOMUSDT | 19% | 11% | 0% | 25% |  |
| HBARUSDT | 19% | 11% | 0% | 25% |  |
| INJUSDT | 19% | 12% | 0% | 27% |  |
| BCHUSDT | 18% | 10% | 0% | 25% |  |
| AAVEUSDT | 18% | 10% | 0% | 26% |  |
| ETCUSDT | 18% | 10% | 0% | 25% |  |
| DOTUSDT | 18% | 10% | 0% | 26% |  |
| TRXUSDT | 18% | 9% | 0% | 25% |  |
| XLMUSDT | 17% | 11% | 0% | 26% |  |
| OPUSDT | 17% | 10% | 0% | 26% |  |
| NEARUSDT | 16% | 9% | 0% | 26% |  |
| XRPUSDT | 16% | 10% | 0% | 24% |  |
| LTCUSDT | 16% | 9% | 0% | 24% |  |
| ARBUSDT | 16% | 10% | 0% | 25% |  |
| APTUSDT | 15% | 10% | 0% | 26% |  |
| SEIUSDT | 15% | 8% | 0% | 24% |  |
| FILUSDT | 14% | 10% | 0% | 27% |  |
| UNIUSDT | 14% | 8% | 0% | 24% |  |
| TIAUSDT | 11% | 9% | 0% | 26% |  |
| WIFUSDT | 9% | 9% | 0% | 27% |  |
