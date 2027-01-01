# Fast scouts (15-minute candles, 4-hour horizon) — forward record

Updated 2027-01-01 14:01 UTC. Predictions so far: 10631; scored (horizon passed): 10481. Current models trained to 2026-11-03; historical rows may use earlier models. Every prediction is written before its outcome is known. Information only: no bot trades these.


Prospective paper markouts: prospective_fastup_summary.json (separate hashed model cohorts; no real fills).
| Scout | forward AUC | flagged calls | hit rate when flagged | base rate | paper P&L of flags after costs |
|---|---|---|---|---|---|
| UpScout | 0.573 | 211 | 19.9% | 12.2% | -38 bp/trade |
| DownScout | 0.687 | 122 | 41.0% | 16.2% | -18 bp/trade |

Skill is real only if forward AUC stays above 0.55 and flagged hit rates stay above the base rate over hundreds of scored calls (history: UpScout AUC 0.61, DownScout 0.57 in 2025–26).

## What it said, and what came

| Scout | it said | it came | scored |
|---|---|---|---|
| UpScout | up to 10% | 9.0% | 4236 |
| UpScout | 10% to 20% | 13.9% | 5698 |
| UpScout | 20% to 30% | 19.2% | 478 |
| DownScout | up to 10% | 8.9% | 4259 |
| DownScout | 10% to 20% | 18.6% | 5427 |
| DownScout | 20% to 30% | 39.7% | 765 |

## Latest call (2027-01-01T13:45 UTC)

| coin | says up move 4h | says down move 4h | says trend turns up | says trend turns down | flags |
|---|---|---|---|---|---|
| TRXUSDT | 25% | 20% | 0% | 32% | UP |
| ADAUSDT | 23% | 23% | 0% | 34% |  |
| UNIUSDT | 22% | 20% | 0% | 31% |  |
| INJUSDT | 22% | 22% | 0% | 33% |  |
| DOTUSDT | 21% | 20% | 0% | 33% |  |
| TIAUSDT | 21% | 22% | 0% | 31% |  |
| ETHUSDT | 20% | 15% | 0% | 25% |  |
| AVAXUSDT | 20% | 19% | 0% | 31% |  |
| ETCUSDT | 19% | 18% | 0% | 29% |  |
| WIFUSDT | 19% | 22% | 0% | 34% |  |
| AAVEUSDT | 19% | 17% | 0% | 30% |  |
| SEIUSDT | 19% | 16% | 0% | 27% |  |
| 1000PEPEUSDT | 19% | 20% | 33% | 0% |  |
| BCHUSDT | 18% | 16% | 0% | 24% |  |
| OPUSDT | 18% | 18% | 0% | 31% |  |
| SUIUSDT | 18% | 17% | 0% | 30% |  |
| SOLUSDT | 18% | 16% | 0% | 28% |  |
| APTUSDT | 18% | 16% | 0% | 30% |  |
| FILUSDT | 18% | 18% | 0% | 32% |  |
| NEARUSDT | 18% | 19% | 0% | 30% |  |
| LINKUSDT | 18% | 18% | 0% | 31% |  |
| DOGEUSDT | 16% | 15% | 0% | 27% |  |
| HBARUSDT | 16% | 16% | 0% | 32% |  |
| XRPUSDT | 15% | 14% | 0% | 26% |  |
| ARBUSDT | 15% | 18% | 0% | 34% |  |
| XLMUSDT | 15% | 16% | 0% | 28% |  |
| LTCUSDT | 15% | 14% | 0% | 26% |  |
| ATOMUSDT | 13% | 12% | 0% | 19% |  |
| BNBUSDT | 12% | 9% | 0% | 21% |  |
| BTCUSDT | 10% | 8% | 24% | 0% |  |
