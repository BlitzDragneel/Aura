# UpScout / DownScout (hourly candles, 24-hour horizon) — forward record

Updated 2027-01-01 07:01 UTC. Predictions so far: 9379; scored (horizon passed): 8658. Current models trained to 2026-12-01; historical rows may use earlier models. Every prediction is written before its outcome is known. Information only: no bot trades these.

| Scout | forward AUC | flagged calls | hit rate when flagged | base rate | paper P&L of flags after costs |
|---|---|---|---|---|---|
| UpScout | 0.614 | 113 | 23.0% | 9.8% | +16 bp/trade |
| DownScout | 0.632 | 94 | 9.6% | 16.2% | -136 bp/trade |

Skill is real only if forward AUC stays above 0.55 and flagged hit rates stay above the base rate over hundreds of scored calls (history: UpScout AUC 0.61, DownScout 0.57 in 2025–26).

## What it said, and what came

| Scout | it said | it came | scored |
|---|---|---|---|
| UpScout | up to 10% | 2.7% | 1879 |
| UpScout | 10% to 20% | 11.2% | 5256 |
| UpScout | 20% to 30% | 13.2% | 1457 |
| DownScout | up to 10% | 7.8% | 2352 |
| DownScout | 10% to 20% | 18.3% | 5599 |
| DownScout | 20% to 30% | 30.2% | 639 |

## Latest call (2027-01-01T06:00 UTC)

| coin | says up move 24h | says down move 24h | says trend turns up | says trend turns down | flags |
|---|---|---|---|---|---|
| NEARUSDT | 19% | 16% | 29% | 0% |  |
| TIAUSDT | 19% | 19% | 0% | 28% |  |
| TRXUSDT | 18% | 12% | 33% | 0% |  |
| FILUSDT | 18% | 16% | 0% | 22% |  |
| UNIUSDT | 17% | 11% | 25% | 0% |  |
| ETHUSDT | 16% | 12% | 27% | 0% |  |
| SEIUSDT | 16% | 15% | 0% | 20% |  |
| ATOMUSDT | 16% | 15% | 24% | 0% |  |
| BNBUSDT | 13% | 12% | 23% | 0% |  |
| WIFUSDT | 13% | 13% | 24% | 0% |  |
| BTCUSDT | 12% | 9% | 22% | 0% |  |
| SUIUSDT | 12% | 13% | 19% | 0% |  |
| DOGEUSDT | 12% | 15% | 19% | 0% |  |
| ADAUSDT | 12% | 14% | 23% | 0% |  |
| OPUSDT | 11% | 14% | 25% | 0% |  |
| SOLUSDT | 11% | 13% | 21% | 0% |  |
| DOTUSDT | 11% | 12% | 20% | 0% |  |
| AAVEUSDT | 11% | 12% | 18% | 0% |  |
| BCHUSDT | 11% | 11% | 20% | 0% |  |
| ETCUSDT | 10% | 15% | 21% | 0% |  |
| INJUSDT | 10% | 13% | 18% | 0% |  |
| LTCUSDT | 10% | 14% | 21% | 0% |  |
| AVAXUSDT | 9% | 17% | 18% | 0% |  |
| LINKUSDT | 9% | 16% | 16% | 0% |  |
| APTUSDT | 9% | 16% | 17% | 0% |  |
| XLMUSDT | 8% | 19% | 19% | 0% |  |
| 1000PEPEUSDT | 8% | 12% | 14% | 0% |  |
| XRPUSDT | 8% | 13% | 16% | 0% |  |
| ARBUSDT | 8% | 20% | 15% | 0% |  |
| HBARUSDT | 7% | 20% | 13% | 0% |  |
