# Fast scouts (15-minute candles, 4-hour horizon) — forward record

Updated 2026-12-28 15:01 UTC. Predictions so far: 7391; scored (horizon passed): 7211. Current models trained to 2026-11-03; historical rows may use earlier models. Every prediction is written before its outcome is known. Information only: no bot trades these.


Prospective paper markouts: prospective_fastup_summary.json (separate hashed model cohorts; no real fills).
| Scout | forward AUC | flagged calls | hit rate when flagged | base rate | paper P&L of flags after costs |
|---|---|---|---|---|---|
| UpScout | 0.579 | 205 | 20.0% | 10.3% | -39 bp/trade |
| DownScout | 0.696 | 113 | 44.2% | 17.8% | -15 bp/trade |

Skill is real only if forward AUC stays above 0.55 and flagged hit rates stay above the base rate over hundreds of scored calls (history: UpScout AUC 0.61, DownScout 0.57 in 2025–26).

## What it said, and what came

| Scout | it said | it came | scored |
|---|---|---|---|
| UpScout | up to 10% | 8.0% | 3306 |
| UpScout | 10% to 20% | 11.5% | 3427 |
| UpScout | 20% to 30% | 19.1% | 409 |
| DownScout | up to 10% | 9.7% | 3208 |
| DownScout | 10% to 20% | 20.8% | 3359 |
| DownScout | 20% to 30% | 43.9% | 615 |

## Latest call (2026-12-28T14:45 UTC)

| coin | says up move 4h | says down move 4h | says trend turns up | says trend turns down | flags |
|---|---|---|---|---|---|
| TRXUSDT | 24% | 28% | 38% | 0% | DOWN TURN↑ |
| AAVEUSDT | 21% | 19% | 0% | 35% |  |
| BNBUSDT | 20% | 21% | 0% | 32% |  |
| BCHUSDT | 19% | 19% | 0% | 32% |  |
| BTCUSDT | 19% | 20% | 0% | 31% |  |
| SOLUSDT | 18% | 20% | 0% | 31% |  |
| ADAUSDT | 18% | 17% | 31% | 0% |  |
| ETHUSDT | 18% | 19% | 0% | 34% |  |
| SUIUSDT | 17% | 20% | 0% | 35% |  |
| TIAUSDT | 17% | 19% | 0% | 31% |  |
| SEIUSDT | 17% | 22% | 28% | 0% |  |
| INJUSDT | 17% | 18% | 0% | 31% |  |
| DOGEUSDT | 17% | 18% | 0% | 30% |  |
| 1000PEPEUSDT | 17% | 17% | 0% | 31% |  |
| ATOMUSDT | 17% | 20% | 0% | 29% |  |
| AVAXUSDT | 17% | 18% | 0% | 30% |  |
| DOTUSDT | 16% | 21% | 0% | 29% |  |
| UNIUSDT | 16% | 17% | 0% | 30% |  |
| WIFUSDT | 16% | 21% | 0% | 31% |  |
| ARBUSDT | 16% | 22% | 0% | 36% |  |
| XLMUSDT | 16% | 21% | 29% | 0% |  |
| LTCUSDT | 16% | 18% | 28% | 0% |  |
| ETCUSDT | 15% | 21% | 28% | 0% |  |
| XRPUSDT | 15% | 20% | 31% | 0% |  |
| HBARUSDT | 15% | 18% | 0% | 31% |  |
| LINKUSDT | 15% | 20% | 0% | 37% |  |
| APTUSDT | 15% | 18% | 0% | 30% |  |
| FILUSDT | 14% | 17% | 26% | 0% |  |
| OPUSDT | 14% | 19% | 0% | 36% |  |
| NEARUSDT | 13% | 18% | 0% | 31% |  |
