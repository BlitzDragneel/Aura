# UpScout / DownScout (hourly candles, 24-hour horizon) — forward record

Updated 2027-01-01 10:01 UTC. Predictions so far: 9469; scored (horizon passed): 8748. Current models trained to 2026-12-01; historical rows may use earlier models. Every prediction is written before its outcome is known. Information only: no bot trades these.

| Scout | forward AUC | flagged calls | hit rate when flagged | base rate | paper P&L of flags after costs |
|---|---|---|---|---|---|
| UpScout | 0.610 | 117 | 22.2% | 9.7% | -1 bp/trade |
| DownScout | 0.631 | 94 | 9.6% | 16.6% | -136 bp/trade |

Skill is real only if forward AUC stays above 0.55 and flagged hit rates stay above the base rate over hundreds of scored calls (history: UpScout AUC 0.61, DownScout 0.57 in 2025–26).

## What it said, and what came

| Scout | it said | it came | scored |
|---|---|---|---|
| UpScout | up to 10% | 2.7% | 1879 |
| UpScout | 10% to 20% | 11.1% | 5302 |
| UpScout | 20% to 30% | 12.8% | 1498 |
| DownScout | up to 10% | 7.8% | 2352 |
| DownScout | 10% to 20% | 18.8% | 5687 |
| DownScout | 20% to 30% | 30.4% | 641 |

## Latest call (2027-01-01T09:00 UTC)

| coin | says up move 24h | says down move 24h | says trend turns up | says trend turns down | flags |
|---|---|---|---|---|---|
| TRXUSDT | 21% | 16% | 32% | 0% |  |
| NEARUSDT | 21% | 16% | 0% | 25% |  |
| TIAUSDT | 19% | 20% | 0% | 27% |  |
| ETHUSDT | 17% | 16% | 0% | 22% |  |
| FILUSDT | 17% | 16% | 0% | 25% |  |
| UNIUSDT | 16% | 13% | 0% | 19% |  |
| SOLUSDT | 15% | 15% | 0% | 20% |  |
| ATOMUSDT | 15% | 17% | 0% | 21% |  |
| BNBUSDT | 14% | 12% | 0% | 17% |  |
| SEIUSDT | 14% | 16% | 0% | 21% |  |
| ADAUSDT | 14% | 15% | 0% | 21% |  |
| BCHUSDT | 13% | 13% | 0% | 16% |  |
| AAVEUSDT | 13% | 15% | 0% | 22% |  |
| SUIUSDT | 12% | 15% | 0% | 18% |  |
| WIFUSDT | 12% | 14% | 0% | 19% |  |
| DOTUSDT | 12% | 13% | 0% | 20% |  |
| BTCUSDT | 11% | 9% | 0% | 16% |  |
| DOGEUSDT | 11% | 16% | 0% | 24% |  |
| ETCUSDT | 11% | 15% | 0% | 20% |  |
| OPUSDT | 11% | 13% | 0% | 19% |  |
| LTCUSDT | 11% | 15% | 21% | 0% |  |
| INJUSDT | 10% | 14% | 19% | 0% |  |
| AVAXUSDT | 10% | 16% | 0% | 21% |  |
| LINKUSDT | 9% | 15% | 0% | 24% |  |
| 1000PEPEUSDT | 9% | 12% | 0% | 24% |  |
| XLMUSDT | 9% | 21% | 20% | 0% |  |
| APTUSDT | 9% | 16% | 0% | 21% |  |
| XRPUSDT | 8% | 13% | 0% | 19% |  |
| HBARUSDT | 8% | 18% | 0% | 22% |  |
| ARBUSDT | 7% | 16% | 15% | 0% |  |
