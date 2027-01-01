# UpScout / DownScout (hourly candles, 24-hour horizon) — forward record

Updated 2027-01-01 20:01 UTC. Predictions so far: 9769; scored (horizon passed): 9048. Current models trained to 2026-12-01; historical rows may use earlier models. Every prediction is written before its outcome is known. Information only: no bot trades these.

| Scout | forward AUC | flagged calls | hit rate when flagged | base rate | paper P&L of flags after costs |
|---|---|---|---|---|---|
| UpScout | 0.598 | 121 | 21.5% | 9.7% | -9 bp/trade |
| DownScout | 0.620 | 95 | 9.5% | 16.4% | -138 bp/trade |

Skill is real only if forward AUC stays above 0.55 and flagged hit rates stay above the base rate over hundreds of scored calls (history: UpScout AUC 0.61, DownScout 0.57 in 2025–26).

## What it said, and what came

| Scout | it said | it came | scored |
|---|---|---|---|
| UpScout | up to 10% | 2.9% | 1887 |
| UpScout | 10% to 20% | 11.1% | 5517 |
| UpScout | 20% to 30% | 12.2% | 1571 |
| DownScout | up to 10% | 7.8% | 2352 |
| DownScout | 10% to 20% | 18.6% | 5904 |
| DownScout | 20% to 30% | 26.9% | 724 |

## Latest call (2027-01-01T19:00 UTC)

| coin | says up move 24h | says down move 24h | says trend turns up | says trend turns down | flags |
|---|---|---|---|---|---|
| TRXUSDT | 16% | 10% | 0% | 19% |  |
| ETHUSDT | 14% | 8% | 0% | 21% |  |
| SOLUSDT | 14% | 9% | 0% | 21% |  |
| WIFUSDT | 13% | 8% | 0% | 20% |  |
| NEARUSDT | 13% | 9% | 0% | 24% |  |
| AAVEUSDT | 13% | 8% | 0% | 22% |  |
| FILUSDT | 12% | 7% | 24% | 0% |  |
| BCHUSDT | 12% | 7% | 0% | 17% |  |
| TIAUSDT | 12% | 14% | 0% | 28% |  |
| SUIUSDT | 12% | 8% | 0% | 19% |  |
| UNIUSDT | 12% | 7% | 0% | 21% |  |
| ETCUSDT | 12% | 10% | 0% | 22% |  |
| SEIUSDT | 12% | 10% | 0% | 22% |  |
| ADAUSDT | 12% | 10% | 0% | 26% |  |
| ATOMUSDT | 11% | 9% | 22% | 0% |  |
| INJUSDT | 11% | 9% | 0% | 22% |  |
| BNBUSDT | 11% | 7% | 20% | 0% |  |
| LINKUSDT | 11% | 9% | 0% | 20% |  |
| DOTUSDT | 10% | 8% | 0% | 20% |  |
| AVAXUSDT | 10% | 7% | 0% | 19% |  |
| OPUSDT | 10% | 9% | 0% | 20% |  |
| LTCUSDT | 10% | 7% | 0% | 19% |  |
| XRPUSDT | 9% | 9% | 0% | 18% |  |
| BTCUSDT | 8% | 7% | 22% | 0% |  |
| APTUSDT | 8% | 10% | 0% | 21% |  |
| DOGEUSDT | 7% | 12% | 0% | 22% |  |
| HBARUSDT | 7% | 11% | 0% | 24% |  |
| XLMUSDT | 7% | 9% | 0% | 17% |  |
| ARBUSDT | 7% | 14% | 0% | 21% |  |
| 1000PEPEUSDT | 6% | 15% | 20% | 0% |  |
