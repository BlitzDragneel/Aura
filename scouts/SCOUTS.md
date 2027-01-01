# UpScout / DownScout (hourly candles, 24-hour horizon) — forward record

Updated 2027-01-01 11:01 UTC. Predictions so far: 9499; scored (horizon passed): 8778. Current models trained to 2026-12-01; historical rows may use earlier models. Every prediction is written before its outcome is known. Information only: no bot trades these.

| Scout | forward AUC | flagged calls | hit rate when flagged | base rate | paper P&L of flags after costs |
|---|---|---|---|---|---|
| UpScout | 0.609 | 118 | 22.0% | 9.6% | -3 bp/trade |
| DownScout | 0.631 | 94 | 9.6% | 16.6% | -136 bp/trade |

Skill is real only if forward AUC stays above 0.55 and flagged hit rates stay above the base rate over hundreds of scored calls (history: UpScout AUC 0.61, DownScout 0.57 in 2025–26).

## What it said, and what came

| Scout | it said | it came | scored |
|---|---|---|---|
| UpScout | up to 10% | 2.7% | 1879 |
| UpScout | 10% to 20% | 11.1% | 5317 |
| UpScout | 20% to 30% | 12.7% | 1512 |
| DownScout | up to 10% | 7.8% | 2352 |
| DownScout | 10% to 20% | 18.8% | 5717 |
| DownScout | 20% to 30% | 30.4% | 641 |

## Latest call (2027-01-01T10:00 UTC)

| coin | says up move 24h | says down move 24h | says trend turns up | says trend turns down | flags |
|---|---|---|---|---|---|
| TRXUSDT | 24% | 15% | 0% | 19% |  |
| NEARUSDT | 22% | 18% | 0% | 27% |  |
| TIAUSDT | 22% | 24% | 0% | 32% |  |
| FILUSDT | 18% | 16% | 0% | 23% |  |
| ETHUSDT | 17% | 15% | 0% | 23% |  |
| ADAUSDT | 17% | 22% | 0% | 28% |  |
| SOLUSDT | 16% | 16% | 0% | 22% |  |
| ATOMUSDT | 16% | 18% | 0% | 22% |  |
| SEIUSDT | 15% | 21% | 0% | 27% |  |
| UNIUSDT | 15% | 13% | 0% | 19% |  |
| ETCUSDT | 14% | 19% | 0% | 26% |  |
| BNBUSDT | 14% | 15% | 0% | 17% |  |
| BCHUSDT | 14% | 12% | 0% | 19% |  |
| OPUSDT | 14% | 19% | 0% | 25% |  |
| AAVEUSDT | 13% | 14% | 0% | 22% |  |
| SUIUSDT | 13% | 17% | 0% | 22% |  |
| WIFUSDT | 13% | 16% | 0% | 21% |  |
| DOTUSDT | 13% | 17% | 0% | 24% |  |
| DOGEUSDT | 13% | 15% | 0% | 21% |  |
| APTUSDT | 13% | 17% | 0% | 26% |  |
| LTCUSDT | 11% | 15% | 22% | 0% |  |
| LINKUSDT | 11% | 16% | 0% | 22% |  |
| AVAXUSDT | 11% | 17% | 0% | 23% |  |
| BTCUSDT | 10% | 9% | 0% | 16% |  |
| INJUSDT | 10% | 15% | 19% | 0% |  |
| 1000PEPEUSDT | 10% | 14% | 0% | 22% |  |
| XRPUSDT | 8% | 12% | 0% | 20% |  |
| ARBUSDT | 8% | 18% | 18% | 0% |  |
| HBARUSDT | 8% | 20% | 0% | 27% |  |
| XLMUSDT | 8% | 20% | 0% | 24% |  |
