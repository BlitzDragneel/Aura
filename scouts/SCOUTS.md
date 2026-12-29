# UpScout / DownScout (hourly candles, 24-hour horizon) — forward record

Updated 2026-12-29 07:01 UTC. Predictions so far: 7219; scored (horizon passed): 6498. Current models trained to 2026-12-01; historical rows may use earlier models. Every prediction is written before its outcome is known. Information only: no bot trades these.

| Scout | forward AUC | flagged calls | hit rate when flagged | base rate | paper P&L of flags after costs |
|---|---|---|---|---|---|
| UpScout | 0.582 | 53 | 15.1% | 6.1% | +3 bp/trade |
| DownScout | 0.685 | 94 | 9.6% | 18.5% | -136 bp/trade |

Skill is real only if forward AUC stays above 0.55 and flagged hit rates stay above the base rate over hundreds of scored calls (history: UpScout AUC 0.61, DownScout 0.57 in 2025–26).

## What it said, and what came

| Scout | it said | it came | scored |
|---|---|---|---|
| UpScout | up to 10% | 2.7% | 1879 |
| UpScout | 10% to 20% | 7.5% | 3814 |
| UpScout | 20% to 30% | 7.1% | 772 |
| DownScout | up to 10% | 7.8% | 2347 |
| DownScout | 10% to 20% | 23.6% | 3511 |
| DownScout | 20% to 30% | 32.2% | 572 |

## Latest call (2026-12-29T06:00 UTC)

| coin | says up move 24h | says down move 24h | says trend turns up | says trend turns down | flags |
|---|---|---|---|---|---|
| TRXUSDT | 29% | 17% | 0% | 22% | UP |
| LTCUSDT | 26% | 14% | 34% | 0% |  |
| SEIUSDT | 21% | 13% | 0% | 23% |  |
| ETCUSDT | 20% | 16% | 0% | 23% |  |
| DOTUSDT | 20% | 13% | 0% | 20% |  |
| LINKUSDT | 19% | 13% | 0% | 23% |  |
| XLMUSDT | 19% | 14% | 0% | 23% |  |
| ATOMUSDT | 19% | 14% | 0% | 20% |  |
| AAVEUSDT | 18% | 15% | 0% | 26% |  |
| UNIUSDT | 18% | 14% | 0% | 25% |  |
| AVAXUSDT | 18% | 14% | 0% | 23% |  |
| SUIUSDT | 18% | 14% | 0% | 24% |  |
| APTUSDT | 18% | 13% | 0% | 24% |  |
| BCHUSDT | 18% | 17% | 0% | 28% |  |
| FILUSDT | 17% | 12% | 0% | 24% |  |
| SOLUSDT | 17% | 16% | 0% | 28% |  |
| ADAUSDT | 17% | 14% | 0% | 24% |  |
| BNBUSDT | 17% | 17% | 0% | 30% |  |
| HBARUSDT | 17% | 13% | 0% | 23% |  |
| WIFUSDT | 17% | 13% | 0% | 22% |  |
| DOGEUSDT | 16% | 15% | 0% | 24% |  |
| ETHUSDT | 16% | 17% | 0% | 26% |  |
| 1000PEPEUSDT | 16% | 14% | 0% | 25% |  |
| TIAUSDT | 16% | 12% | 0% | 24% |  |
| XRPUSDT | 16% | 13% | 0% | 23% |  |
| OPUSDT | 15% | 13% | 0% | 26% |  |
| ARBUSDT | 15% | 13% | 0% | 23% |  |
| NEARUSDT | 14% | 12% | 0% | 23% |  |
| INJUSDT | 14% | 13% | 0% | 29% |  |
| BTCUSDT | 13% | 18% | 0% | 30% |  |
