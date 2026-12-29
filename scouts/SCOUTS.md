# UpScout / DownScout (hourly candles, 24-hour horizon) — forward record

Updated 2026-12-29 11:01 UTC. Predictions so far: 7339; scored (horizon passed): 6618. Current models trained to 2026-12-01; historical rows may use earlier models. Every prediction is written before its outcome is known. Information only: no bot trades these.

| Scout | forward AUC | flagged calls | hit rate when flagged | base rate | paper P&L of flags after costs |
|---|---|---|---|---|---|
| UpScout | 0.579 | 53 | 15.1% | 6.2% | +3 bp/trade |
| DownScout | 0.678 | 94 | 9.6% | 18.1% | -136 bp/trade |

Skill is real only if forward AUC stays above 0.55 and flagged hit rates stay above the base rate over hundreds of scored calls (history: UpScout AUC 0.61, DownScout 0.57 in 2025–26).

## What it said, and what came

| Scout | it said | it came | scored |
|---|---|---|---|
| UpScout | up to 10% | 2.7% | 1879 |
| UpScout | 10% to 20% | 7.7% | 3927 |
| UpScout | 20% to 30% | 7.1% | 779 |
| DownScout | up to 10% | 7.8% | 2347 |
| DownScout | 10% to 20% | 22.9% | 3623 |
| DownScout | 20% to 30% | 31.7% | 580 |

## Latest call (2026-12-29T10:00 UTC)

| coin | says up move 24h | says down move 24h | says trend turns up | says trend turns down | flags |
|---|---|---|---|---|---|
| ETCUSDT | 29% | 16% | 0% | 26% | UP |
| LTCUSDT | 28% | 14% | 0% | 22% |  |
| XLMUSDT | 25% | 15% | 0% | 25% |  |
| TRXUSDT | 25% | 19% | 0% | 26% |  |
| APTUSDT | 24% | 15% | 0% | 29% |  |
| 1000PEPEUSDT | 21% | 19% | 0% | 26% |  |
| DOGEUSDT | 21% | 15% | 26% | 0% |  |
| ATOMUSDT | 20% | 13% | 0% | 23% |  |
| DOTUSDT | 20% | 14% | 0% | 22% |  |
| SEIUSDT | 20% | 13% | 0% | 24% |  |
| LINKUSDT | 20% | 14% | 0% | 24% |  |
| AVAXUSDT | 20% | 17% | 0% | 25% |  |
| ADAUSDT | 19% | 16% | 0% | 26% |  |
| SUIUSDT | 19% | 15% | 0% | 25% |  |
| ARBUSDT | 18% | 14% | 0% | 28% |  |
| AAVEUSDT | 17% | 16% | 0% | 26% |  |
| XRPUSDT | 17% | 14% | 28% | 0% |  |
| WIFUSDT | 17% | 14% | 0% | 25% |  |
| SOLUSDT | 17% | 18% | 0% | 29% |  |
| FILUSDT | 17% | 14% | 0% | 25% |  |
| HBARUSDT | 16% | 14% | 0% | 26% |  |
| UNIUSDT | 16% | 17% | 0% | 26% |  |
| OPUSDT | 15% | 16% | 0% | 26% |  |
| BNBUSDT | 15% | 18% | 0% | 25% |  |
| ETHUSDT | 15% | 17% | 0% | 27% |  |
| TIAUSDT | 14% | 13% | 0% | 25% |  |
| BCHUSDT | 14% | 16% | 0% | 30% |  |
| NEARUSDT | 14% | 12% | 0% | 22% |  |
| INJUSDT | 13% | 16% | 0% | 30% |  |
| BTCUSDT | 13% | 16% | 0% | 20% |  |
