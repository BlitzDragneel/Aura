# UpScout / DownScout (hourly candles, 24-hour horizon) — forward record

Updated 2026-12-27 17:01 UTC. Predictions so far: 6079; scored (horizon passed): 5358. Current models trained to 2026-12-01; historical rows may use earlier models. Every prediction is written before its outcome is known. Information only: no bot trades these.

| Scout | forward AUC | flagged calls | hit rate when flagged | base rate | paper P&L of flags after costs |
|---|---|---|---|---|---|
| UpScout | 0.588 | 53 | 15.1% | 7.2% | +3 bp/trade |
| DownScout | 0.644 | 92 | 7.6% | 14.9% | -148 bp/trade |

Skill is real only if forward AUC stays above 0.55 and flagged hit rates stay above the base rate over hundreds of scored calls (history: UpScout AUC 0.61, DownScout 0.57 in 2025–26).

## What it said, and what came

| Scout | it said | it came | scored |
|---|---|---|---|
| UpScout | up to 10% | 3.2% | 1583 |
| UpScout | 10% to 20% | 8.9% | 3096 |
| UpScout | 20% to 30% | 8.5% | 646 |
| DownScout | up to 10% | 8.4% | 2185 |
| DownScout | 10% to 20% | 18.5% | 2643 |
| DownScout | 20% to 30% | 26.0% | 462 |

## Latest call (2026-12-27T16:00 UTC)

| coin | says up move 24h | says down move 24h | says trend turns up | says trend turns down | flags |
|---|---|---|---|---|---|
| BNBUSDT | 26% | 20% | 0% | 41% | TURN↓ |
| BTCUSDT | 25% | 17% | 0% | 36% |  |
| ETHUSDT | 24% | 16% | 0% | 36% |  |
| TRXUSDT | 22% | 18% | 0% | 32% |  |
| XRPUSDT | 22% | 18% | 0% | 26% |  |
| OPUSDT | 21% | 19% | 0% | 35% |  |
| UNIUSDT | 20% | 12% | 0% | 28% |  |
| BCHUSDT | 20% | 18% | 0% | 42% | TURN↓ |
| XLMUSDT | 19% | 25% | 0% | 32% |  |
| LTCUSDT | 19% | 16% | 0% | 37% |  |
| AAVEUSDT | 18% | 17% | 0% | 37% |  |
| INJUSDT | 18% | 16% | 0% | 29% |  |
| ADAUSDT | 17% | 16% | 0% | 25% |  |
| DOGEUSDT | 16% | 18% | 0% | 23% |  |
| NEARUSDT | 16% | 17% | 28% | 0% |  |
| DOTUSDT | 16% | 20% | 0% | 32% |  |
| TIAUSDT | 16% | 18% | 0% | 35% |  |
| ARBUSDT | 15% | 14% | 28% | 0% |  |
| LINKUSDT | 15% | 20% | 0% | 41% | TURN↓ |
| ETCUSDT | 15% | 24% | 0% | 40% | TURN↓ |
| FILUSDT | 15% | 15% | 0% | 35% |  |
| SOLUSDT | 14% | 18% | 0% | 38% |  |
| 1000PEPEUSDT | 14% | 19% | 25% | 0% |  |
| APTUSDT | 14% | 17% | 0% | 33% |  |
| HBARUSDT | 14% | 15% | 0% | 29% |  |
| SEIUSDT | 14% | 14% | 0% | 23% |  |
| ATOMUSDT | 14% | 17% | 0% | 26% |  |
| AVAXUSDT | 13% | 18% | 0% | 33% |  |
| WIFUSDT | 12% | 19% | 0% | 38% |  |
| SUIUSDT | 12% | 21% | 0% | 37% |  |
