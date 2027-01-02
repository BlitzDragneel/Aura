# UpScout / DownScout (hourly candles, 24-hour horizon) — forward record

Updated 2027-01-02 04:01 UTC. Predictions so far: 10009; scored (horizon passed): 9288. Current models trained to 2026-12-01; historical rows may use earlier models. Every prediction is written before its outcome is known. Information only: no bot trades these.

| Scout | forward AUC | flagged calls | hit rate when flagged | base rate | paper P&L of flags after costs |
|---|---|---|---|---|---|
| UpScout | 0.601 | 121 | 21.5% | 9.4% | -9 bp/trade |
| DownScout | 0.621 | 95 | 9.5% | 17.3% | -138 bp/trade |

Skill is real only if forward AUC stays above 0.55 and flagged hit rates stay above the base rate over hundreds of scored calls (history: UpScout AUC 0.61, DownScout 0.57 in 2025–26).

## What it said, and what came

| Scout | it said | it came | scored |
|---|---|---|---|
| UpScout | up to 10% | 2.7% | 1966 |
| UpScout | 10% to 20% | 10.8% | 5672 |
| UpScout | 20% to 30% | 12.2% | 1577 |
| DownScout | up to 10% | 7.8% | 2352 |
| DownScout | 10% to 20% | 19.7% | 6106 |
| DownScout | 20% to 30% | 28.5% | 762 |

## Latest call (2027-01-02T03:00 UTC)

| coin | says up move 24h | says down move 24h | says trend turns up | says trend turns down | flags |
|---|---|---|---|---|---|
| TRXUSDT | 14% | 21% | 30% | 0% |  |
| NEARUSDT | 12% | 11% | 29% | 0% |  |
| XLMUSDT | 12% | 19% | 28% | 0% |  |
| XRPUSDT | 11% | 18% | 27% | 0% |  |
| ARBUSDT | 11% | 21% | 33% | 0% |  |
| ETCUSDT | 11% | 20% | 25% | 0% |  |
| AVAXUSDT | 11% | 19% | 27% | 0% |  |
| ATOMUSDT | 10% | 19% | 20% | 0% |  |
| UNIUSDT | 10% | 12% | 21% | 0% |  |
| TIAUSDT | 9% | 14% | 21% | 0% |  |
| LTCUSDT | 9% | 18% | 22% | 0% |  |
| APTUSDT | 9% | 19% | 27% | 0% |  |
| DOGEUSDT | 9% | 16% | 26% | 0% |  |
| 1000PEPEUSDT | 9% | 21% | 18% | 0% |  |
| HBARUSDT | 8% | 18% | 25% | 0% |  |
| ETHUSDT | 8% | 11% | 22% | 0% |  |
| BCHUSDT | 8% | 14% | 21% | 0% |  |
| SUIUSDT | 8% | 18% | 23% | 0% |  |
| LINKUSDT | 8% | 16% | 21% | 0% |  |
| AAVEUSDT | 8% | 13% | 20% | 0% |  |
| BNBUSDT | 8% | 14% | 21% | 0% |  |
| SOLUSDT | 8% | 16% | 21% | 0% |  |
| ADAUSDT | 8% | 19% | 21% | 0% |  |
| DOTUSDT | 7% | 15% | 23% | 0% |  |
| INJUSDT | 7% | 15% | 22% | 0% |  |
| BTCUSDT | 7% | 15% | 21% | 0% |  |
| OPUSDT | 7% | 14% | 20% | 0% |  |
| FILUSDT | 7% | 14% | 20% | 0% |  |
| SEIUSDT | 7% | 16% | 22% | 0% |  |
| WIFUSDT | 7% | 18% | 20% | 0% |  |
