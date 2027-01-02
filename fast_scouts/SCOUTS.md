# Fast scouts (15-minute candles, 4-hour horizon) — forward record

Updated 2027-01-02 09:01 UTC. Predictions so far: 11261; scored (horizon passed): 11111. Current models trained to 2026-11-03; historical rows may use earlier models. Every prediction is written before its outcome is known. Information only: no bot trades these.


Prospective paper markouts: prospective_fastup_summary.json (separate hashed model cohorts; no real fills).
| Scout | forward AUC | flagged calls | hit rate when flagged | base rate | paper P&L of flags after costs |
|---|---|---|---|---|---|
| UpScout | 0.573 | 215 | 19.5% | 11.5% | -38 bp/trade |
| DownScout | 0.664 | 123 | 41.5% | 17.5% | -15 bp/trade |

Skill is real only if forward AUC stays above 0.55 and flagged hit rates stay above the base rate over hundreds of scored calls (history: UpScout AUC 0.61, DownScout 0.57 in 2025–26).

## What it said, and what came

| Scout | it said | it came | scored |
|---|---|---|---|
| UpScout | up to 10% | 8.5% | 4484 |
| UpScout | 10% to 20% | 13.1% | 6058 |
| UpScout | 20% to 30% | 18.4% | 499 |
| DownScout | up to 10% | 10.6% | 4520 |
| DownScout | 10% to 20% | 20.1% | 5769 |
| DownScout | 20% to 30% | 39.0% | 792 |

## Latest call (2027-01-02T08:45 UTC)

| coin | says up move 4h | says down move 4h | says trend turns up | says trend turns down | flags |
|---|---|---|---|---|---|
| INJUSDT | 8% | 11% | 22% | 0% |  |
| TRXUSDT | 8% | 10% | 28% | 0% |  |
| XRPUSDT | 7% | 8% | 25% | 0% |  |
| BCHUSDT | 7% | 8% | 24% | 0% |  |
| 1000PEPEUSDT | 7% | 10% | 21% | 0% |  |
| LTCUSDT | 6% | 8% | 23% | 0% |  |
| UNIUSDT | 6% | 9% | 24% | 0% |  |
| NEARUSDT | 6% | 8% | 23% | 0% |  |
| DOGEUSDT | 6% | 7% | 18% | 0% |  |
| BTCUSDT | 6% | 8% | 22% | 0% |  |
| LINKUSDT | 6% | 8% | 21% | 0% |  |
| ETHUSDT | 6% | 8% | 24% | 0% |  |
| AVAXUSDT | 5% | 9% | 21% | 0% |  |
| BNBUSDT | 5% | 7% | 22% | 0% |  |
| OPUSDT | 5% | 7% | 22% | 0% |  |
| ADAUSDT | 5% | 9% | 22% | 0% |  |
| SOLUSDT | 5% | 8% | 21% | 0% |  |
| ARBUSDT | 5% | 7% | 21% | 0% |  |
| ATOMUSDT | 5% | 7% | 0% | 26% |  |
| SEIUSDT | 5% | 7% | 20% | 0% |  |
| FILUSDT | 5% | 8% | 23% | 0% |  |
| AAVEUSDT | 5% | 6% | 0% | 25% |  |
| APTUSDT | 5% | 8% | 18% | 0% |  |
| XLMUSDT | 5% | 7% | 19% | 0% |  |
| HBARUSDT | 5% | 8% | 19% | 0% |  |
| SUIUSDT | 5% | 8% | 20% | 0% |  |
| TIAUSDT | 4% | 6% | 17% | 0% |  |
| DOTUSDT | 4% | 7% | 20% | 0% |  |
| WIFUSDT | 4% | 5% | 18% | 0% |  |
| ETCUSDT | 4% | 7% | 17% | 0% |  |
