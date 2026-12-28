# Fast scouts (15-minute candles, 4-hour horizon) — forward record

Updated 2026-12-28 13:01 UTC. Predictions so far: 7331; scored (horizon passed): 7151. Current models trained to 2026-11-03; historical rows may use earlier models. Every prediction is written before its outcome is known. Information only: no bot trades these.


Prospective paper markouts: prospective_fastup_summary.json (separate hashed model cohorts; no real fills).
| Scout | forward AUC | flagged calls | hit rate when flagged | base rate | paper P&L of flags after costs |
|---|---|---|---|---|---|
| UpScout | 0.582 | 205 | 20.0% | 10.4% | -39 bp/trade |
| DownScout | 0.698 | 113 | 44.2% | 17.9% | -15 bp/trade |

Skill is real only if forward AUC stays above 0.55 and flagged hit rates stay above the base rate over hundreds of scored calls (history: UpScout AUC 0.61, DownScout 0.57 in 2025–26).

## What it said, and what came

| Scout | it said | it came | scored |
|---|---|---|---|
| UpScout | up to 10% | 8.0% | 3306 |
| UpScout | 10% to 20% | 11.7% | 3370 |
| UpScout | 20% to 30% | 19.2% | 406 |
| DownScout | up to 10% | 9.7% | 3208 |
| DownScout | 10% to 20% | 21.1% | 3299 |
| DownScout | 20% to 30% | 43.9% | 615 |

## Latest call (2026-12-28T12:45 UTC)

| coin | says up move 4h | says down move 4h | says trend turns up | says trend turns down | flags |
|---|---|---|---|---|---|
| TRXUSDT | 23% | 27% | 35% | 0% | DOWN |
| ETCUSDT | 17% | 19% | 0% | 38% |  |
| XLMUSDT | 17% | 21% | 32% | 0% |  |
| LTCUSDT | 17% | 20% | 30% | 0% |  |
| BCHUSDT | 17% | 18% | 0% | 36% |  |
| ATOMUSDT | 17% | 22% | 0% | 37% |  |
| ADAUSDT | 15% | 19% | 0% | 34% |  |
| 1000PEPEUSDT | 15% | 20% | 27% | 0% |  |
| BNBUSDT | 15% | 21% | 0% | 40% | TURN↓ |
| ARBUSDT | 15% | 16% | 26% | 0% |  |
| TIAUSDT | 15% | 19% | 0% | 38% | TURN↓ |
| APTUSDT | 15% | 18% | 0% | 35% |  |
| INJUSDT | 14% | 19% | 0% | 40% | TURN↓ |
| WIFUSDT | 14% | 19% | 0% | 35% |  |
| SEIUSDT | 14% | 19% | 27% | 0% |  |
| SOLUSDT | 14% | 18% | 22% | 0% |  |
| HBARUSDT | 14% | 19% | 0% | 36% |  |
| DOTUSDT | 14% | 18% | 0% | 36% |  |
| AVAXUSDT | 14% | 19% | 0% | 36% |  |
| AAVEUSDT | 14% | 19% | 24% | 0% |  |
| BTCUSDT | 14% | 17% | 21% | 0% |  |
| XRPUSDT | 13% | 19% | 28% | 0% |  |
| DOGEUSDT | 13% | 17% | 0% | 37% |  |
| UNIUSDT | 13% | 16% | 0% | 37% |  |
| SUIUSDT | 13% | 19% | 0% | 38% | TURN↓ |
| LINKUSDT | 13% | 19% | 26% | 0% |  |
| OPUSDT | 13% | 19% | 26% | 0% |  |
| FILUSDT | 12% | 18% | 0% | 38% | TURN↓ |
| NEARUSDT | 12% | 18% | 0% | 35% |  |
| ETHUSDT | 11% | 18% | 24% | 0% |  |
