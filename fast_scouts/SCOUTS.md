# Fast scouts (15-minute candles, 4-hour horizon) — forward record

Updated 2027-01-01 09:01 UTC. Predictions so far: 10451; scored (horizon passed): 10301. Current models trained to 2026-11-03; historical rows may use earlier models. Every prediction is written before its outcome is known. Information only: no bot trades these.


Prospective paper markouts: prospective_fastup_summary.json (separate hashed model cohorts; no real fills).
| Scout | forward AUC | flagged calls | hit rate when flagged | base rate | paper P&L of flags after costs |
|---|---|---|---|---|---|
| UpScout | 0.580 | 210 | 20.0% | 11.9% | -38 bp/trade |
| DownScout | 0.683 | 122 | 41.0% | 16.4% | -18 bp/trade |

Skill is real only if forward AUC stays above 0.55 and flagged hit rates stay above the base rate over hundreds of scored calls (history: UpScout AUC 0.61, DownScout 0.57 in 2025–26).

## What it said, and what came

| Scout | it said | it came | scored |
|---|---|---|---|
| UpScout | up to 10% | 8.3% | 4078 |
| UpScout | 10% to 20% | 13.8% | 5678 |
| UpScout | 20% to 30% | 19.3% | 476 |
| DownScout | up to 10% | 9.2% | 4111 |
| DownScout | 10% to 20% | 18.7% | 5395 |
| DownScout | 20% to 30% | 39.7% | 765 |

## Latest call (2027-01-01T08:45 UTC)

| coin | says up move 4h | says down move 4h | says trend turns up | says trend turns down | flags |
|---|---|---|---|---|---|
| TRXUSDT | 14% | 9% | 0% | 22% |  |
| NEARUSDT | 13% | 13% | 0% | 31% |  |
| TIAUSDT | 12% | 11% | 0% | 26% |  |
| OPUSDT | 10% | 10% | 0% | 25% |  |
| FILUSDT | 10% | 11% | 0% | 31% |  |
| SEIUSDT | 9% | 8% | 0% | 24% |  |
| INJUSDT | 9% | 10% | 0% | 27% |  |
| DOTUSDT | 8% | 9% | 0% | 24% |  |
| ATOMUSDT | 7% | 8% | 0% | 23% |  |
| APTUSDT | 7% | 8% | 0% | 22% |  |
| BNBUSDT | 7% | 8% | 20% | 0% |  |
| ETCUSDT | 7% | 8% | 0% | 22% |  |
| ADAUSDT | 7% | 9% | 0% | 24% |  |
| WIFUSDT | 7% | 8% | 0% | 24% |  |
| 1000PEPEUSDT | 7% | 7% | 0% | 21% |  |
| DOGEUSDT | 6% | 8% | 0% | 22% |  |
| AVAXUSDT | 6% | 7% | 0% | 19% |  |
| UNIUSDT | 6% | 7% | 0% | 22% |  |
| XLMUSDT | 6% | 7% | 0% | 20% |  |
| LTCUSDT | 6% | 7% | 0% | 21% |  |
| SUIUSDT | 6% | 6% | 0% | 20% |  |
| ETHUSDT | 6% | 6% | 0% | 21% |  |
| AAVEUSDT | 5% | 6% | 0% | 21% |  |
| BCHUSDT | 5% | 5% | 0% | 18% |  |
| ARBUSDT | 5% | 6% | 0% | 17% |  |
| HBARUSDT | 5% | 7% | 0% | 20% |  |
| SOLUSDT | 5% | 6% | 0% | 20% |  |
| LINKUSDT | 5% | 5% | 0% | 19% |  |
| XRPUSDT | 4% | 4% | 0% | 14% |  |
| BTCUSDT | 4% | 4% | 0% | 14% |  |
