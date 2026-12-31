# UpScout / DownScout (hourly candles, 24-hour horizon) — forward record

Updated 2026-12-31 11:01 UTC. Predictions so far: 8779; scored (horizon passed): 8058. Current models trained to 2026-12-01; historical rows may use earlier models. Every prediction is written before its outcome is known. Information only: no bot trades these.

| Scout | forward AUC | flagged calls | hit rate when flagged | base rate | paper P&L of flags after costs |
|---|---|---|---|---|---|
| UpScout | 0.626 | 77 | 28.6% | 9.7% | +64 bp/trade |
| DownScout | 0.651 | 94 | 9.6% | 15.4% | -136 bp/trade |

Skill is real only if forward AUC stays above 0.55 and flagged hit rates stay above the base rate over hundreds of scored calls (history: UpScout AUC 0.61, DownScout 0.57 in 2025–26).

## What it said, and what came

| Scout | it said | it came | scored |
|---|---|---|---|
| UpScout | up to 10% | 2.7% | 1879 |
| UpScout | 10% to 20% | 11.2% | 4988 |
| UpScout | 20% to 30% | 14.0% | 1146 |
| DownScout | up to 10% | 7.8% | 2352 |
| DownScout | 10% to 20% | 17.3% | 5020 |
| DownScout | 20% to 30% | 29.9% | 618 |

## Latest call (2026-12-31T10:00 UTC)

| coin | says up move 24h | says down move 24h | says trend turns up | says trend turns down | flags |
|---|---|---|---|---|---|
| ATOMUSDT | 32% | 16% | 0% | 25% | UP |
| NEARUSDT | 25% | 14% | 0% | 23% |  |
| SEIUSDT | 24% | 15% | 0% | 27% |  |
| BNBUSDT | 24% | 15% | 0% | 26% |  |
| LTCUSDT | 24% | 13% | 0% | 22% |  |
| TRXUSDT | 23% | 15% | 34% | 0% |  |
| DOGEUSDT | 23% | 12% | 0% | 23% |  |
| ETCUSDT | 22% | 13% | 0% | 23% |  |
| ADAUSDT | 22% | 13% | 0% | 24% |  |
| AVAXUSDT | 21% | 15% | 0% | 27% |  |
| SOLUSDT | 20% | 14% | 0% | 25% |  |
| XLMUSDT | 20% | 19% | 0% | 32% |  |
| BTCUSDT | 20% | 14% | 0% | 26% |  |
| APTUSDT | 20% | 13% | 0% | 26% |  |
| XRPUSDT | 20% | 15% | 0% | 24% |  |
| SUIUSDT | 20% | 13% | 0% | 27% |  |
| ETHUSDT | 19% | 14% | 0% | 23% |  |
| LINKUSDT | 19% | 12% | 0% | 24% |  |
| TIAUSDT | 19% | 15% | 0% | 26% |  |
| ARBUSDT | 19% | 16% | 0% | 28% |  |
| 1000PEPEUSDT | 18% | 14% | 0% | 26% |  |
| BCHUSDT | 18% | 14% | 0% | 26% |  |
| INJUSDT | 18% | 13% | 0% | 24% |  |
| FILUSDT | 17% | 13% | 0% | 25% |  |
| OPUSDT | 17% | 13% | 0% | 27% |  |
| DOTUSDT | 17% | 15% | 0% | 24% |  |
| UNIUSDT | 16% | 15% | 0% | 23% |  |
| HBARUSDT | 16% | 15% | 0% | 27% |  |
| AAVEUSDT | 16% | 11% | 0% | 23% |  |
| WIFUSDT | 15% | 13% | 0% | 28% |  |
