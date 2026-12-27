# UpScout / DownScout (hourly candles, 24-hour horizon) — forward record

Updated 2026-12-27 20:01 UTC. Predictions so far: 6169; scored (horizon passed): 5448. Current models trained to 2026-12-01; historical rows may use earlier models. Every prediction is written before its outcome is known. Information only: no bot trades these.

| Scout | forward AUC | flagged calls | hit rate when flagged | base rate | paper P&L of flags after costs |
|---|---|---|---|---|---|
| UpScout | 0.594 | 53 | 15.1% | 7.0% | +3 bp/trade |
| DownScout | 0.647 | 92 | 7.6% | 14.6% | -148 bp/trade |

Skill is real only if forward AUC stays above 0.55 and flagged hit rates stay above the base rate over hundreds of scored calls (history: UpScout AUC 0.61, DownScout 0.57 in 2025–26).

## What it said, and what came

| Scout | it said | it came | scored |
|---|---|---|---|
| UpScout | up to 10% | 3.1% | 1666 |
| UpScout | 10% to 20% | 8.8% | 3103 |
| UpScout | 20% to 30% | 8.5% | 646 |
| DownScout | up to 10% | 8.2% | 2239 |
| DownScout | 10% to 20% | 18.3% | 2679 |
| DownScout | 20% to 30% | 26.0% | 462 |

## Latest call (2026-12-27T19:00 UTC)

| coin | says up move 24h | says down move 24h | says trend turns up | says trend turns down | flags |
|---|---|---|---|---|---|
| BNBUSDT | 23% | 18% | 0% | 38% |  |
| TRXUSDT | 22% | 18% | 0% | 28% |  |
| BTCUSDT | 22% | 17% | 0% | 36% |  |
| ETHUSDT | 20% | 16% | 0% | 38% |  |
| OPUSDT | 20% | 22% | 0% | 35% |  |
| AAVEUSDT | 20% | 17% | 0% | 38% |  |
| BCHUSDT | 20% | 15% | 0% | 36% |  |
| LTCUSDT | 19% | 14% | 0% | 34% |  |
| XLMUSDT | 19% | 29% | 25% | 0% | DOWN |
| XRPUSDT | 18% | 18% | 0% | 26% |  |
| UNIUSDT | 18% | 14% | 0% | 35% |  |
| LINKUSDT | 18% | 20% | 0% | 42% | TURN↓ |
| INJUSDT | 17% | 17% | 26% | 0% |  |
| FILUSDT | 17% | 16% | 0% | 35% |  |
| SOLUSDT | 17% | 17% | 0% | 39% | TURN↓ |
| ATOMUSDT | 15% | 22% | 0% | 25% |  |
| SUIUSDT | 15% | 19% | 0% | 32% |  |
| ADAUSDT | 14% | 16% | 23% | 0% |  |
| SEIUSDT | 14% | 16% | 0% | 23% |  |
| HBARUSDT | 14% | 14% | 0% | 30% |  |
| ETCUSDT | 14% | 23% | 0% | 42% | TURN↓ |
| TIAUSDT | 13% | 16% | 0% | 29% |  |
| NEARUSDT | 13% | 15% | 21% | 0% |  |
| APTUSDT | 13% | 16% | 0% | 27% |  |
| WIFUSDT | 13% | 19% | 0% | 35% |  |
| ARBUSDT | 12% | 18% | 21% | 0% |  |
| DOGEUSDT | 12% | 16% | 0% | 27% |  |
| DOTUSDT | 12% | 22% | 0% | 31% |  |
| AVAXUSDT | 12% | 16% | 0% | 29% |  |
| 1000PEPEUSDT | 11% | 18% | 0% | 31% |  |
