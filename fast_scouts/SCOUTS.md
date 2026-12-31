# Fast scouts (15-minute candles, 4-hour horizon) — forward record

Updated 2026-12-31 05:01 UTC. Predictions so far: 9491; scored (horizon passed): 9341. Current models trained to 2026-11-03; historical rows may use earlier models. Every prediction is written before its outcome is known. Information only: no bot trades these.


Prospective paper markouts: prospective_fastup_summary.json (separate hashed model cohorts; no real fills).
| Scout | forward AUC | flagged calls | hit rate when flagged | base rate | paper P&L of flags after costs |
|---|---|---|---|---|---|
| UpScout | 0.573 | 210 | 20.0% | 12.8% | -38 bp/trade |
| DownScout | 0.666 | 121 | 41.3% | 16.1% | -18 bp/trade |

Skill is real only if forward AUC stays above 0.55 and flagged hit rates stay above the base rate over hundreds of scored calls (history: UpScout AUC 0.61, DownScout 0.57 in 2025–26).

## What it said, and what came

| Scout | it said | it came | scored |
|---|---|---|---|
| UpScout | up to 10% | 9.1% | 3607 |
| UpScout | 10% to 20% | 14.8% | 5193 |
| UpScout | 20% to 30% | 19.5% | 472 |
| DownScout | up to 10% | 9.8% | 3498 |
| DownScout | 10% to 20% | 17.1% | 5071 |
| DownScout | 20% to 30% | 38.7% | 742 |

## Latest call (2026-12-31T04:45 UTC)

| coin | says up move 4h | says down move 4h | says trend turns up | says trend turns down | flags |
|---|---|---|---|---|---|
| TRXUSDT | 21% | 9% | 39% | 0% | TURN↑ |
| BNBUSDT | 18% | 7% | 0% | 21% |  |
| ATOMUSDT | 17% | 9% | 0% | 22% |  |
| BTCUSDT | 16% | 6% | 0% | 20% |  |
| ETHUSDT | 14% | 6% | 0% | 19% |  |
| XRPUSDT | 14% | 7% | 22% | 0% |  |
| 1000PEPEUSDT | 14% | 7% | 31% | 0% |  |
| XLMUSDT | 14% | 6% | 0% | 19% |  |
| SOLUSDT | 13% | 7% | 22% | 0% |  |
| AVAXUSDT | 13% | 7% | 28% | 0% |  |
| ADAUSDT | 13% | 6% | 21% | 0% |  |
| BCHUSDT | 13% | 6% | 0% | 20% |  |
| NEARUSDT | 13% | 7% | 0% | 20% |  |
| SUIUSDT | 13% | 7% | 0% | 19% |  |
| LTCUSDT | 13% | 6% | 0% | 21% |  |
| DOGEUSDT | 13% | 7% | 0% | 20% |  |
| UNIUSDT | 12% | 5% | 24% | 0% |  |
| INJUSDT | 12% | 6% | 0% | 18% |  |
| SEIUSDT | 12% | 6% | 20% | 0% |  |
| ETCUSDT | 12% | 6% | 21% | 0% |  |
| HBARUSDT | 12% | 5% | 24% | 0% |  |
| LINKUSDT | 12% | 5% | 22% | 0% |  |
| DOTUSDT | 12% | 6% | 0% | 18% |  |
| AAVEUSDT | 12% | 5% | 28% | 0% |  |
| APTUSDT | 11% | 6% | 0% | 19% |  |
| ARBUSDT | 11% | 6% | 0% | 18% |  |
| FILUSDT | 11% | 6% | 25% | 0% |  |
| TIAUSDT | 10% | 6% | 0% | 21% |  |
| OPUSDT | 10% | 4% | 22% | 0% |  |
| WIFUSDT | 9% | 6% | 20% | 0% |  |
