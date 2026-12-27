# UpScout / DownScout (hourly candles, 24-hour horizon) — forward record

Updated 2026-12-27 16:01 UTC. Predictions so far: 6049; scored (horizon passed): 5328. Current models trained to 2026-12-01; historical rows may use earlier models. Every prediction is written before its outcome is known. Information only: no bot trades these.

| Scout | forward AUC | flagged calls | hit rate when flagged | base rate | paper P&L of flags after costs |
|---|---|---|---|---|---|
| UpScout | 0.585 | 53 | 15.1% | 7.2% | +3 bp/trade |
| DownScout | 0.643 | 92 | 7.6% | 14.9% | -148 bp/trade |

Skill is real only if forward AUC stays above 0.55 and flagged hit rates stay above the base rate over hundreds of scored calls (history: UpScout AUC 0.61, DownScout 0.57 in 2025–26).

## What it said, and what came

| Scout | it said | it came | scored |
|---|---|---|---|
| UpScout | up to 10% | 3.3% | 1556 |
| UpScout | 10% to 20% | 8.9% | 3093 |
| UpScout | 20% to 30% | 8.5% | 646 |
| DownScout | up to 10% | 8.5% | 2160 |
| DownScout | 10% to 20% | 18.6% | 2638 |
| DownScout | 20% to 30% | 26.0% | 462 |

## Latest call (2026-12-27T15:00 UTC)

| coin | says up move 24h | says down move 24h | says trend turns up | says trend turns down | flags |
|---|---|---|---|---|---|
| BNBUSDT | 26% | 19% | 0% | 40% | TURN↓ |
| XRPUSDT | 24% | 17% | 0% | 31% |  |
| BTCUSDT | 24% | 18% | 0% | 34% |  |
| ETHUSDT | 24% | 18% | 0% | 37% |  |
| TRXUSDT | 22% | 20% | 0% | 32% |  |
| BCHUSDT | 21% | 19% | 0% | 41% | TURN↓ |
| UNIUSDT | 20% | 14% | 0% | 29% |  |
| OPUSDT | 20% | 20% | 0% | 39% | TURN↓ |
| XLMUSDT | 19% | 26% | 0% | 42% | TURN↓ |
| LTCUSDT | 19% | 19% | 0% | 38% | TURN↓ |
| AAVEUSDT | 18% | 17% | 0% | 36% |  |
| INJUSDT | 17% | 16% | 26% | 0% |  |
| ADAUSDT | 17% | 19% | 0% | 26% |  |
| HBARUSDT | 17% | 17% | 0% | 30% |  |
| LINKUSDT | 16% | 20% | 0% | 41% | TURN↓ |
| NEARUSDT | 15% | 16% | 30% | 0% |  |
| 1000PEPEUSDT | 15% | 18% | 25% | 0% |  |
| FILUSDT | 15% | 16% | 0% | 36% |  |
| SOLUSDT | 15% | 17% | 0% | 39% | TURN↓ |
| DOGEUSDT | 14% | 20% | 0% | 23% |  |
| ARBUSDT | 14% | 15% | 25% | 0% |  |
| DOTUSDT | 14% | 19% | 0% | 39% | TURN↓ |
| APTUSDT | 14% | 16% | 0% | 36% |  |
| ATOMUSDT | 14% | 17% | 0% | 31% |  |
| TIAUSDT | 13% | 16% | 0% | 35% |  |
| SEIUSDT | 13% | 15% | 0% | 27% |  |
| SUIUSDT | 13% | 18% | 0% | 36% |  |
| ETCUSDT | 12% | 23% | 0% | 39% | TURN↓ |
| AVAXUSDT | 12% | 17% | 0% | 29% |  |
| WIFUSDT | 11% | 19% | 0% | 37% |  |
