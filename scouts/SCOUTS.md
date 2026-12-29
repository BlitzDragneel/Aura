# UpScout / DownScout (hourly candles, 24-hour horizon) — forward record

Updated 2026-12-29 03:01 UTC. Predictions so far: 7099; scored (horizon passed): 6378. Current models trained to 2026-12-01; historical rows may use earlier models. Every prediction is written before its outcome is known. Information only: no bot trades these.

| Scout | forward AUC | flagged calls | hit rate when flagged | base rate | paper P&L of flags after costs |
|---|---|---|---|---|---|
| UpScout | 0.584 | 53 | 15.1% | 6.1% | +3 bp/trade |
| DownScout | 0.691 | 94 | 9.6% | 18.8% | -136 bp/trade |

Skill is real only if forward AUC stays above 0.55 and flagged hit rates stay above the base rate over hundreds of scored calls (history: UpScout AUC 0.61, DownScout 0.57 in 2025–26).

## What it said, and what came

| Scout | it said | it came | scored |
|---|---|---|---|
| UpScout | up to 10% | 2.7% | 1879 |
| UpScout | 10% to 20% | 7.4% | 3706 |
| UpScout | 20% to 30% | 7.2% | 760 |
| DownScout | up to 10% | 7.8% | 2347 |
| DownScout | 10% to 20% | 24.3% | 3402 |
| DownScout | 20% to 30% | 32.8% | 561 |

## Latest call (2026-12-29T02:00 UTC)

| coin | says up move 24h | says down move 24h | says trend turns up | says trend turns down | flags |
|---|---|---|---|---|---|
| LTCUSDT | 26% | 14% | 36% | 0% |  |
| TRXUSDT | 24% | 16% | 0% | 23% |  |
| DOTUSDT | 22% | 12% | 0% | 22% |  |
| APTUSDT | 21% | 13% | 0% | 24% |  |
| XLMUSDT | 21% | 14% | 0% | 25% |  |
| SEIUSDT | 21% | 14% | 0% | 25% |  |
| LINKUSDT | 20% | 14% | 0% | 24% |  |
| AVAXUSDT | 19% | 14% | 0% | 24% |  |
| UNIUSDT | 19% | 17% | 0% | 28% |  |
| BCHUSDT | 19% | 16% | 0% | 27% |  |
| ATOMUSDT | 19% | 13% | 23% | 0% |  |
| AAVEUSDT | 19% | 15% | 0% | 27% |  |
| ARBUSDT | 18% | 12% | 0% | 23% |  |
| HBARUSDT | 18% | 13% | 0% | 24% |  |
| 1000PEPEUSDT | 18% | 14% | 0% | 25% |  |
| FILUSDT | 18% | 13% | 0% | 26% |  |
| TIAUSDT | 17% | 11% | 0% | 24% |  |
| ETCUSDT | 17% | 14% | 0% | 26% |  |
| ADAUSDT | 17% | 14% | 0% | 25% |  |
| BNBUSDT | 17% | 17% | 0% | 29% |  |
| DOGEUSDT | 17% | 14% | 0% | 24% |  |
| ETHUSDT | 16% | 15% | 0% | 28% |  |
| SUIUSDT | 16% | 14% | 0% | 24% |  |
| SOLUSDT | 16% | 16% | 0% | 29% |  |
| OPUSDT | 16% | 13% | 0% | 26% |  |
| WIFUSDT | 16% | 13% | 24% | 0% |  |
| XRPUSDT | 16% | 13% | 0% | 26% |  |
| BTCUSDT | 15% | 17% | 0% | 28% |  |
| INJUSDT | 14% | 13% | 0% | 27% |  |
| NEARUSDT | 13% | 11% | 0% | 25% |  |
