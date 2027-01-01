# UpScout / DownScout (hourly candles, 24-hour horizon) — forward record

Updated 2027-01-01 19:01 UTC. Predictions so far: 9739; scored (horizon passed): 9018. Current models trained to 2026-12-01; historical rows may use earlier models. Every prediction is written before its outcome is known. Information only: no bot trades these.

| Scout | forward AUC | flagged calls | hit rate when flagged | base rate | paper P&L of flags after costs |
|---|---|---|---|---|---|
| UpScout | 0.598 | 121 | 21.5% | 9.7% | -9 bp/trade |
| DownScout | 0.621 | 95 | 9.5% | 16.4% | -138 bp/trade |

Skill is real only if forward AUC stays above 0.55 and flagged hit rates stay above the base rate over hundreds of scored calls (history: UpScout AUC 0.61, DownScout 0.57 in 2025–26).

## What it said, and what came

| Scout | it said | it came | scored |
|---|---|---|---|
| UpScout | up to 10% | 2.9% | 1886 |
| UpScout | 10% to 20% | 11.1% | 5489 |
| UpScout | 20% to 30% | 12.2% | 1570 |
| DownScout | up to 10% | 7.8% | 2352 |
| DownScout | 10% to 20% | 18.7% | 5875 |
| DownScout | 20% to 30% | 27.0% | 723 |

## Latest call (2027-01-01T18:00 UTC)

| coin | says up move 24h | says down move 24h | says trend turns up | says trend turns down | flags |
|---|---|---|---|---|---|
| TRXUSDT | 15% | 13% | 0% | 20% |  |
| ETHUSDT | 13% | 9% | 0% | 21% |  |
| WIFUSDT | 13% | 10% | 0% | 22% |  |
| AAVEUSDT | 12% | 10% | 0% | 24% |  |
| NEARUSDT | 12% | 10% | 0% | 26% |  |
| UNIUSDT | 12% | 8% | 0% | 19% |  |
| BCHUSDT | 12% | 8% | 0% | 18% |  |
| INJUSDT | 12% | 9% | 0% | 22% |  |
| SOLUSDT | 11% | 8% | 0% | 20% |  |
| TIAUSDT | 11% | 14% | 0% | 29% |  |
| FILUSDT | 11% | 9% | 22% | 0% |  |
| ADAUSDT | 11% | 10% | 0% | 25% |  |
| OPUSDT | 10% | 11% | 0% | 22% |  |
| SUIUSDT | 10% | 8% | 0% | 19% |  |
| ATOMUSDT | 10% | 10% | 0% | 22% |  |
| AVAXUSDT | 10% | 9% | 0% | 19% |  |
| ETCUSDT | 10% | 8% | 0% | 20% |  |
| SEIUSDT | 10% | 11% | 0% | 23% |  |
| BNBUSDT | 10% | 7% | 0% | 13% |  |
| DOTUSDT | 10% | 8% | 0% | 19% |  |
| LTCUSDT | 9% | 8% | 0% | 18% |  |
| XRPUSDT | 8% | 9% | 0% | 18% |  |
| LINKUSDT | 8% | 9% | 0% | 19% |  |
| APTUSDT | 8% | 10% | 0% | 21% |  |
| BTCUSDT | 8% | 7% | 21% | 0% |  |
| DOGEUSDT | 7% | 13% | 0% | 23% |  |
| ARBUSDT | 7% | 17% | 0% | 28% |  |
| 1000PEPEUSDT | 7% | 16% | 18% | 0% |  |
| HBARUSDT | 7% | 10% | 0% | 21% |  |
| XLMUSDT | 6% | 10% | 0% | 19% |  |
