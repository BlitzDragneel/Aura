# UpScout / DownScout (hourly candles, 24-hour horizon) — forward record

Updated 2026-12-27 19:48 UTC. Predictions so far: 6139; scored (horizon passed): 5418. Current models trained to 2026-12-01; historical rows may use earlier models. Every prediction is written before its outcome is known. Information only: no bot trades these.

| Scout | forward AUC | flagged calls | hit rate when flagged | base rate | paper P&L of flags after costs |
|---|---|---|---|---|---|
| UpScout | 0.592 | 53 | 15.1% | 7.1% | +3 bp/trade |
| DownScout | 0.646 | 92 | 7.6% | 14.7% | -148 bp/trade |

Skill is real only if forward AUC stays above 0.55 and flagged hit rates stay above the base rate over hundreds of scored calls (history: UpScout AUC 0.61, DownScout 0.57 in 2025–26).

## What it said, and what came

| Scout | it said | it came | scored |
|---|---|---|---|
| UpScout | up to 10% | 3.1% | 1637 |
| UpScout | 10% to 20% | 8.8% | 3102 |
| UpScout | 20% to 30% | 8.5% | 646 |
| DownScout | up to 10% | 8.3% | 2216 |
| DownScout | 10% to 20% | 18.3% | 2672 |
| DownScout | 20% to 30% | 26.0% | 462 |

## Latest call (2026-12-27T18:00 UTC)

| coin | says up move 24h | says down move 24h | says trend turns up | says trend turns down | flags |
|---|---|---|---|---|---|
| BNBUSDT | 23% | 20% | 0% | 39% | TURN↓ |
| BTCUSDT | 22% | 20% | 0% | 36% |  |
| TRXUSDT | 22% | 20% | 0% | 31% |  |
| ETHUSDT | 20% | 18% | 0% | 38% |  |
| UNIUSDT | 20% | 15% | 0% | 30% |  |
| OPUSDT | 20% | 22% | 0% | 38% | TURN↓ |
| XLMUSDT | 20% | 29% | 23% | 0% | DOWN |
| LTCUSDT | 19% | 15% | 0% | 33% |  |
| BCHUSDT | 19% | 19% | 0% | 39% | TURN↓ |
| AAVEUSDT | 19% | 19% | 0% | 37% |  |
| INJUSDT | 19% | 18% | 23% | 0% |  |
| XRPUSDT | 18% | 20% | 0% | 32% |  |
| NEARUSDT | 18% | 15% | 20% | 0% |  |
| LINKUSDT | 17% | 22% | 0% | 43% | TURN↓ |
| ADAUSDT | 16% | 18% | 21% | 0% |  |
| SOLUSDT | 16% | 20% | 0% | 38% |  |
| FILUSDT | 16% | 17% | 0% | 36% |  |
| TIAUSDT | 15% | 18% | 0% | 32% |  |
| SEIUSDT | 15% | 17% | 0% | 24% |  |
| SUIUSDT | 15% | 21% | 0% | 36% |  |
| APTUSDT | 14% | 18% | 0% | 27% |  |
| HBARUSDT | 14% | 15% | 0% | 29% |  |
| 1000PEPEUSDT | 14% | 20% | 0% | 33% |  |
| ETCUSDT | 14% | 24% | 0% | 39% | TURN↓ |
| ARBUSDT | 14% | 17% | 20% | 0% |  |
| DOTUSDT | 14% | 22% | 0% | 32% |  |
| ATOMUSDT | 13% | 20% | 0% | 28% |  |
| AVAXUSDT | 13% | 19% | 0% | 30% |  |
| DOGEUSDT | 13% | 19% | 0% | 29% |  |
| WIFUSDT | 12% | 21% | 0% | 37% |  |
