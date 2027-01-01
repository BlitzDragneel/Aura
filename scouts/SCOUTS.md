# UpScout / DownScout (hourly candles, 24-hour horizon) — forward record

Updated 2027-01-01 09:01 UTC. Predictions so far: 9439; scored (horizon passed): 8718. Current models trained to 2026-12-01; historical rows may use earlier models. Every prediction is written before its outcome is known. Information only: no bot trades these.

| Scout | forward AUC | flagged calls | hit rate when flagged | base rate | paper P&L of flags after costs |
|---|---|---|---|---|---|
| UpScout | 0.612 | 116 | 22.4% | 9.7% | +4 bp/trade |
| DownScout | 0.631 | 94 | 9.6% | 16.5% | -136 bp/trade |

Skill is real only if forward AUC stays above 0.55 and flagged hit rates stay above the base rate over hundreds of scored calls (history: UpScout AUC 0.61, DownScout 0.57 in 2025–26).

## What it said, and what came

| Scout | it said | it came | scored |
|---|---|---|---|
| UpScout | up to 10% | 2.7% | 1879 |
| UpScout | 10% to 20% | 11.1% | 5290 |
| UpScout | 20% to 30% | 13.0% | 1481 |
| DownScout | up to 10% | 7.8% | 2352 |
| DownScout | 10% to 20% | 18.7% | 5657 |
| DownScout | 20% to 30% | 30.4% | 641 |

## Latest call (2027-01-01T08:00 UTC)

| coin | says up move 24h | says down move 24h | says trend turns up | says trend turns down | flags |
|---|---|---|---|---|---|
| TRXUSDT | 22% | 12% | 30% | 0% |  |
| NEARUSDT | 19% | 16% | 0% | 24% |  |
| TIAUSDT | 18% | 17% | 0% | 27% |  |
| ATOMUSDT | 16% | 16% | 23% | 0% |  |
| FILUSDT | 15% | 16% | 0% | 28% |  |
| UNIUSDT | 15% | 12% | 0% | 15% |  |
| ETHUSDT | 14% | 11% | 0% | 16% |  |
| SEIUSDT | 13% | 14% | 0% | 20% |  |
| BNBUSDT | 13% | 13% | 0% | 15% |  |
| SOLUSDT | 13% | 14% | 0% | 16% |  |
| ADAUSDT | 12% | 13% | 0% | 19% |  |
| WIFUSDT | 12% | 13% | 0% | 18% |  |
| SUIUSDT | 12% | 14% | 0% | 19% |  |
| INJUSDT | 11% | 13% | 20% | 0% |  |
| BTCUSDT | 11% | 9% | 0% | 12% |  |
| DOTUSDT | 11% | 12% | 0% | 17% |  |
| OPUSDT | 11% | 14% | 0% | 18% |  |
| LTCUSDT | 10% | 16% | 21% | 0% |  |
| ETCUSDT | 10% | 17% | 0% | 20% |  |
| BCHUSDT | 10% | 10% | 0% | 16% |  |
| AVAXUSDT | 9% | 16% | 0% | 22% |  |
| AAVEUSDT | 9% | 12% | 0% | 16% |  |
| APTUSDT | 9% | 17% | 0% | 21% |  |
| HBARUSDT | 8% | 21% | 15% | 0% |  |
| XLMUSDT | 8% | 19% | 21% | 0% |  |
| DOGEUSDT | 8% | 14% | 0% | 19% |  |
| 1000PEPEUSDT | 8% | 12% | 0% | 20% |  |
| LINKUSDT | 7% | 15% | 0% | 20% |  |
| ARBUSDT | 7% | 16% | 15% | 0% |  |
| XRPUSDT | 7% | 13% | 0% | 18% |  |
