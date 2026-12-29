# UpScout / DownScout (hourly candles, 24-hour horizon) — forward record

Updated 2026-12-29 04:01 UTC. Predictions so far: 7129; scored (horizon passed): 6408. Current models trained to 2026-12-01; historical rows may use earlier models. Every prediction is written before its outcome is known. Information only: no bot trades these.

| Scout | forward AUC | flagged calls | hit rate when flagged | base rate | paper P&L of flags after costs |
|---|---|---|---|---|---|
| UpScout | 0.583 | 53 | 15.1% | 6.1% | +3 bp/trade |
| DownScout | 0.689 | 94 | 9.6% | 18.7% | -136 bp/trade |

Skill is real only if forward AUC stays above 0.55 and flagged hit rates stay above the base rate over hundreds of scored calls (history: UpScout AUC 0.61, DownScout 0.57 in 2025–26).

## What it said, and what came

| Scout | it said | it came | scored |
|---|---|---|---|
| UpScout | up to 10% | 2.7% | 1879 |
| UpScout | 10% to 20% | 7.5% | 3731 |
| UpScout | 20% to 30% | 7.2% | 765 |
| DownScout | up to 10% | 7.8% | 2347 |
| DownScout | 10% to 20% | 24.1% | 3429 |
| DownScout | 20% to 30% | 32.6% | 564 |

## Latest call (2026-12-29T03:00 UTC)

| coin | says up move 24h | says down move 24h | says trend turns up | says trend turns down | flags |
|---|---|---|---|---|---|
| LTCUSDT | 29% | 15% | 36% | 0% | UP |
| TRXUSDT | 24% | 19% | 0% | 24% |  |
| SUIUSDT | 23% | 15% | 0% | 26% |  |
| LINKUSDT | 23% | 17% | 0% | 26% |  |
| SEIUSDT | 22% | 16% | 0% | 25% |  |
| APTUSDT | 22% | 14% | 0% | 26% |  |
| ADAUSDT | 21% | 15% | 0% | 25% |  |
| AAVEUSDT | 21% | 19% | 0% | 29% |  |
| DOTUSDT | 21% | 13% | 0% | 22% |  |
| UNIUSDT | 21% | 21% | 0% | 27% |  |
| HBARUSDT | 21% | 15% | 0% | 26% |  |
| ETCUSDT | 20% | 16% | 0% | 26% |  |
| FILUSDT | 20% | 16% | 0% | 25% |  |
| AVAXUSDT | 20% | 15% | 0% | 26% |  |
| ATOMUSDT | 19% | 14% | 0% | 26% |  |
| 1000PEPEUSDT | 19% | 15% | 0% | 27% |  |
| XLMUSDT | 19% | 13% | 0% | 26% |  |
| TIAUSDT | 19% | 16% | 0% | 26% |  |
| BCHUSDT | 19% | 17% | 0% | 27% |  |
| BNBUSDT | 18% | 19% | 0% | 31% |  |
| ARBUSDT | 18% | 14% | 0% | 24% |  |
| OPUSDT | 18% | 16% | 0% | 27% |  |
| WIFUSDT | 18% | 14% | 0% | 26% |  |
| INJUSDT | 18% | 18% | 0% | 29% |  |
| DOGEUSDT | 18% | 15% | 0% | 26% |  |
| ETHUSDT | 17% | 19% | 0% | 30% |  |
| XRPUSDT | 17% | 14% | 0% | 23% |  |
| SOLUSDT | 16% | 17% | 0% | 30% |  |
| BTCUSDT | 16% | 21% | 0% | 30% |  |
| NEARUSDT | 15% | 15% | 0% | 27% |  |
