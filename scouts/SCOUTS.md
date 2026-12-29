# UpScout / DownScout (hourly candles, 24-hour horizon) — forward record

Updated 2026-12-29 05:01 UTC. Predictions so far: 7159; scored (horizon passed): 6438. Current models trained to 2026-12-01; historical rows may use earlier models. Every prediction is written before its outcome is known. Information only: no bot trades these.

| Scout | forward AUC | flagged calls | hit rate when flagged | base rate | paper P&L of flags after costs |
|---|---|---|---|---|---|
| UpScout | 0.583 | 53 | 15.1% | 6.1% | +3 bp/trade |
| DownScout | 0.688 | 94 | 9.6% | 18.6% | -136 bp/trade |

Skill is real only if forward AUC stays above 0.55 and flagged hit rates stay above the base rate over hundreds of scored calls (history: UpScout AUC 0.61, DownScout 0.57 in 2025–26).

## What it said, and what came

| Scout | it said | it came | scored |
|---|---|---|---|
| UpScout | up to 10% | 2.7% | 1879 |
| UpScout | 10% to 20% | 7.5% | 3757 |
| UpScout | 20% to 30% | 7.2% | 769 |
| DownScout | up to 10% | 7.8% | 2347 |
| DownScout | 10% to 20% | 24.0% | 3457 |
| DownScout | 20% to 30% | 32.5% | 566 |

## Latest call (2026-12-29T04:00 UTC)

| coin | says up move 24h | says down move 24h | says trend turns up | says trend turns down | flags |
|---|---|---|---|---|---|
| LTCUSDT | 29% | 16% | 36% | 0% | UP |
| TRXUSDT | 28% | 17% | 0% | 27% |  |
| DOTUSDT | 22% | 13% | 0% | 22% |  |
| SEIUSDT | 21% | 13% | 0% | 26% |  |
| ETCUSDT | 21% | 15% | 0% | 28% |  |
| LINKUSDT | 20% | 15% | 0% | 26% |  |
| HBARUSDT | 19% | 14% | 0% | 26% |  |
| APTUSDT | 19% | 13% | 0% | 27% |  |
| UNIUSDT | 19% | 17% | 0% | 30% |  |
| AVAXUSDT | 19% | 15% | 0% | 27% |  |
| AAVEUSDT | 18% | 15% | 0% | 29% |  |
| FILUSDT | 18% | 13% | 0% | 26% |  |
| SUIUSDT | 18% | 13% | 0% | 26% |  |
| BNBUSDT | 18% | 16% | 0% | 32% |  |
| ATOMUSDT | 17% | 14% | 0% | 26% |  |
| ADAUSDT | 17% | 13% | 0% | 26% |  |
| TIAUSDT | 17% | 13% | 0% | 28% |  |
| BCHUSDT | 16% | 16% | 0% | 29% |  |
| OPUSDT | 16% | 13% | 0% | 28% |  |
| WIFUSDT | 16% | 13% | 0% | 26% |  |
| XRPUSDT | 16% | 13% | 0% | 26% |  |
| INJUSDT | 16% | 15% | 0% | 28% |  |
| DOGEUSDT | 16% | 14% | 0% | 25% |  |
| 1000PEPEUSDT | 15% | 13% | 0% | 28% |  |
| SOLUSDT | 15% | 15% | 0% | 29% |  |
| XLMUSDT | 15% | 13% | 0% | 26% |  |
| ARBUSDT | 15% | 14% | 0% | 27% |  |
| ETHUSDT | 14% | 17% | 0% | 30% |  |
| BTCUSDT | 14% | 18% | 0% | 33% |  |
| NEARUSDT | 14% | 13% | 0% | 27% |  |
