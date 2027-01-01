# Fast scouts (15-minute candles, 4-hour horizon) — forward record

Updated 2027-01-01 05:01 UTC. Predictions so far: 10331; scored (horizon passed): 10151. Current models trained to 2026-11-03; historical rows may use earlier models. Every prediction is written before its outcome is known. Information only: no bot trades these.


Prospective paper markouts: prospective_fastup_summary.json (separate hashed model cohorts; no real fills).
| Scout | forward AUC | flagged calls | hit rate when flagged | base rate | paper P&L of flags after costs |
|---|---|---|---|---|---|
| UpScout | 0.578 | 210 | 20.0% | 12.0% | -38 bp/trade |
| DownScout | 0.679 | 122 | 41.0% | 16.7% | -18 bp/trade |

Skill is real only if forward AUC stays above 0.55 and flagged hit rates stay above the base rate over hundreds of scored calls (history: UpScout AUC 0.61, DownScout 0.57 in 2025–26).

## What it said, and what came

| Scout | it said | it came | scored |
|---|---|---|---|
| UpScout | up to 10% | 8.5% | 3938 |
| UpScout | 10% to 20% | 13.8% | 5668 |
| UpScout | 20% to 30% | 19.3% | 476 |
| DownScout | up to 10% | 9.5% | 3977 |
| DownScout | 10% to 20% | 18.8% | 5379 |
| DownScout | 20% to 30% | 39.7% | 765 |

## Latest call (2027-01-01T04:45 UTC)

| coin | says up move 4h | says down move 4h | says trend turns up | says trend turns down | flags |
|---|---|---|---|---|---|
| FILUSDT | 11% | 10% | 0% | 23% |  |
| TRXUSDT | 10% | 9% | 0% | 20% |  |
| BNBUSDT | 9% | 9% | 0% | 23% |  |
| SOLUSDT | 8% | 7% | 0% | 19% |  |
| WIFUSDT | 8% | 8% | 0% | 22% |  |
| TIAUSDT | 7% | 8% | 0% | 24% |  |
| SEIUSDT | 7% | 8% | 0% | 20% |  |
| INJUSDT | 7% | 10% | 0% | 24% |  |
| AAVEUSDT | 7% | 7% | 22% | 0% |  |
| ADAUSDT | 7% | 8% | 21% | 0% |  |
| UNIUSDT | 7% | 7% | 0% | 21% |  |
| LTCUSDT | 7% | 10% | 22% | 0% |  |
| APTUSDT | 7% | 7% | 20% | 0% |  |
| ATOMUSDT | 6% | 7% | 0% | 20% |  |
| BCHUSDT | 6% | 8% | 0% | 21% |  |
| HBARUSDT | 6% | 7% | 0% | 20% |  |
| OPUSDT | 6% | 6% | 0% | 22% |  |
| AVAXUSDT | 6% | 8% | 19% | 0% |  |
| SUIUSDT | 6% | 7% | 18% | 0% |  |
| LINKUSDT | 6% | 7% | 19% | 0% |  |
| ETCUSDT | 6% | 7% | 0% | 20% |  |
| XLMUSDT | 6% | 6% | 18% | 0% |  |
| DOTUSDT | 5% | 5% | 0% | 18% |  |
| DOGEUSDT | 5% | 7% | 0% | 18% |  |
| XRPUSDT | 5% | 6% | 0% | 18% |  |
| ETHUSDT | 5% | 6% | 17% | 0% |  |
| NEARUSDT | 5% | 6% | 0% | 23% |  |
| 1000PEPEUSDT | 5% | 5% | 0% | 16% |  |
| ARBUSDT | 5% | 7% | 18% | 0% |  |
| BTCUSDT | 5% | 6% | 0% | 16% |  |
