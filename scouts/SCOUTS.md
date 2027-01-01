# UpScout / DownScout (hourly candles, 24-hour horizon) — forward record

Updated 2027-01-01 15:01 UTC. Predictions so far: 9619; scored (horizon passed): 8898. Current models trained to 2026-12-01; historical rows may use earlier models. Every prediction is written before its outcome is known. Information only: no bot trades these.

| Scout | forward AUC | flagged calls | hit rate when flagged | base rate | paper P&L of flags after costs |
|---|---|---|---|---|---|
| UpScout | 0.605 | 121 | 21.5% | 9.5% | -9 bp/trade |
| DownScout | 0.629 | 94 | 9.6% | 16.6% | -136 bp/trade |

Skill is real only if forward AUC stays above 0.55 and flagged hit rates stay above the base rate over hundreds of scored calls (history: UpScout AUC 0.61, DownScout 0.57 in 2025–26).

## What it said, and what came

| Scout | it said | it came | scored |
|---|---|---|---|
| UpScout | up to 10% | 2.7% | 1879 |
| UpScout | 10% to 20% | 10.9% | 5383 |
| UpScout | 20% to 30% | 12.3% | 1563 |
| DownScout | up to 10% | 7.8% | 2352 |
| DownScout | 10% to 20% | 18.8% | 5836 |
| DownScout | 20% to 30% | 30.4% | 642 |

## Latest call (2027-01-01T14:00 UTC)

| coin | says up move 24h | says down move 24h | says trend turns up | says trend turns down | flags |
|---|---|---|---|---|---|
| TRXUSDT | 19% | 17% | 0% | 24% |  |
| NEARUSDT | 17% | 16% | 0% | 29% |  |
| TIAUSDT | 16% | 23% | 0% | 33% |  |
| ADAUSDT | 15% | 20% | 0% | 27% |  |
| WIFUSDT | 13% | 15% | 0% | 26% |  |
| ETHUSDT | 13% | 12% | 0% | 24% |  |
| UNIUSDT | 13% | 12% | 0% | 22% |  |
| OPUSDT | 12% | 16% | 0% | 25% |  |
| AAVEUSDT | 12% | 12% | 0% | 22% |  |
| ATOMUSDT | 12% | 14% | 0% | 27% |  |
| SEIUSDT | 11% | 16% | 0% | 24% |  |
| FILUSDT | 11% | 13% | 25% | 0% |  |
| SOLUSDT | 11% | 12% | 0% | 23% |  |
| SUIUSDT | 11% | 13% | 0% | 22% |  |
| DOTUSDT | 10% | 14% | 0% | 24% |  |
| INJUSDT | 10% | 14% | 0% | 22% |  |
| APTUSDT | 10% | 15% | 0% | 23% |  |
| ETCUSDT | 10% | 14% | 0% | 22% |  |
| AVAXUSDT | 9% | 13% | 0% | 22% |  |
| BNBUSDT | 9% | 11% | 0% | 19% |  |
| BCHUSDT | 9% | 11% | 0% | 21% |  |
| BTCUSDT | 8% | 10% | 0% | 22% |  |
| 1000PEPEUSDT | 8% | 20% | 19% | 0% |  |
| LINKUSDT | 8% | 15% | 0% | 24% |  |
| DOGEUSDT | 7% | 14% | 0% | 22% |  |
| ARBUSDT | 7% | 17% | 0% | 21% |  |
| LTCUSDT | 6% | 15% | 17% | 0% |  |
| XRPUSDT | 6% | 14% | 0% | 21% |  |
| HBARUSDT | 6% | 16% | 0% | 25% |  |
| XLMUSDT | 6% | 16% | 0% | 21% |  |
