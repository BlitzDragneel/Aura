# Fast scouts (15-minute candles, 4-hour horizon) — forward record

Updated 2026-12-31 10:01 UTC. Predictions so far: 9671; scored (horizon passed): 9521. Current models trained to 2026-11-03; historical rows may use earlier models. Every prediction is written before its outcome is known. Information only: no bot trades these.


Prospective paper markouts: prospective_fastup_summary.json (separate hashed model cohorts; no real fills).
| Scout | forward AUC | flagged calls | hit rate when flagged | base rate | paper P&L of flags after costs |
|---|---|---|---|---|---|
| UpScout | 0.574 | 210 | 20.0% | 12.7% | -38 bp/trade |
| DownScout | 0.664 | 121 | 41.3% | 16.1% | -18 bp/trade |

Skill is real only if forward AUC stays above 0.55 and flagged hit rates stay above the base rate over hundreds of scored calls (history: UpScout AUC 0.61, DownScout 0.57 in 2025–26).

## What it said, and what came

| Scout | it said | it came | scored |
|---|---|---|---|
| UpScout | up to 10% | 9.0% | 3649 |
| UpScout | 10% to 20% | 14.6% | 5330 |
| UpScout | 20% to 30% | 19.5% | 473 |
| DownScout | up to 10% | 9.9% | 3661 |
| DownScout | 10% to 20% | 17.3% | 5088 |
| DownScout | 20% to 30% | 38.7% | 742 |

## Latest call (2026-12-31T09:45 UTC)

| coin | says up move 4h | says down move 4h | says trend turns up | says trend turns down | flags |
|---|---|---|---|---|---|
| ATOMUSDT | 20% | 15% | 0% | 32% |  |
| TRXUSDT | 14% | 13% | 0% | 30% |  |
| SEIUSDT | 13% | 10% | 0% | 30% |  |
| ETCUSDT | 13% | 12% | 0% | 27% |  |
| BNBUSDT | 13% | 10% | 25% | 0% |  |
| BTCUSDT | 13% | 9% | 22% | 0% |  |
| ETHUSDT | 13% | 10% | 24% | 0% |  |
| LTCUSDT | 12% | 10% | 0% | 26% |  |
| BCHUSDT | 12% | 11% | 24% | 0% |  |
| AVAXUSDT | 11% | 11% | 24% | 0% |  |
| ADAUSDT | 11% | 11% | 0% | 29% |  |
| XRPUSDT | 11% | 12% | 23% | 0% |  |
| DOGEUSDT | 11% | 11% | 22% | 0% |  |
| FILUSDT | 11% | 10% | 22% | 0% |  |
| SUIUSDT | 11% | 10% | 24% | 0% |  |
| INJUSDT | 11% | 9% | 21% | 0% |  |
| TIAUSDT | 11% | 11% | 16% | 0% |  |
| SOLUSDT | 10% | 11% | 22% | 0% |  |
| LINKUSDT | 10% | 10% | 23% | 0% |  |
| XLMUSDT | 10% | 14% | 23% | 0% |  |
| ARBUSDT | 10% | 9% | 24% | 0% |  |
| HBARUSDT | 10% | 10% | 24% | 0% |  |
| APTUSDT | 9% | 10% | 22% | 0% |  |
| DOTUSDT | 9% | 10% | 19% | 0% |  |
| 1000PEPEUSDT | 9% | 9% | 22% | 0% |  |
| AAVEUSDT | 9% | 9% | 21% | 0% |  |
| UNIUSDT | 9% | 10% | 17% | 0% |  |
| NEARUSDT | 9% | 8% | 0% | 29% |  |
| OPUSDT | 9% | 10% | 20% | 0% |  |
| WIFUSDT | 7% | 7% | 17% | 0% |  |
