# UpScout / DownScout (hourly candles, 24-hour horizon) — forward record

Updated 2027-01-01 21:01 UTC. Predictions so far: 9799; scored (horizon passed): 9078. Current models trained to 2026-12-01; historical rows may use earlier models. Every prediction is written before its outcome is known. Information only: no bot trades these.

| Scout | forward AUC | flagged calls | hit rate when flagged | base rate | paper P&L of flags after costs |
|---|---|---|---|---|---|
| UpScout | 0.597 | 121 | 21.5% | 9.6% | -9 bp/trade |
| DownScout | 0.618 | 95 | 9.5% | 16.3% | -138 bp/trade |

Skill is real only if forward AUC stays above 0.55 and flagged hit rates stay above the base rate over hundreds of scored calls (history: UpScout AUC 0.61, DownScout 0.57 in 2025–26).

## What it said, and what came

| Scout | it said | it came | scored |
|---|---|---|---|
| UpScout | up to 10% | 2.9% | 1888 |
| UpScout | 10% to 20% | 11.1% | 5545 |
| UpScout | 20% to 30% | 12.2% | 1572 |
| DownScout | up to 10% | 7.8% | 2352 |
| DownScout | 10% to 20% | 18.5% | 5931 |
| DownScout | 20% to 30% | 26.8% | 727 |

## Latest call (2027-01-01T20:00 UTC)

| coin | says up move 24h | says down move 24h | says trend turns up | says trend turns down | flags |
|---|---|---|---|---|---|
| TRXUSDT | 15% | 9% | 0% | 19% |  |
| ETHUSDT | 14% | 10% | 0% | 22% |  |
| NEARUSDT | 14% | 11% | 0% | 26% |  |
| SOLUSDT | 13% | 9% | 0% | 20% |  |
| UNIUSDT | 13% | 9% | 0% | 22% |  |
| TIAUSDT | 12% | 15% | 0% | 30% |  |
| AAVEUSDT | 12% | 8% | 0% | 22% |  |
| WIFUSDT | 11% | 10% | 0% | 22% |  |
| FILUSDT | 11% | 9% | 24% | 0% |  |
| LTCUSDT | 11% | 7% | 0% | 19% |  |
| SUIUSDT | 11% | 8% | 0% | 20% |  |
| ETCUSDT | 11% | 10% | 0% | 20% |  |
| OPUSDT | 11% | 8% | 0% | 20% |  |
| SEIUSDT | 10% | 13% | 0% | 26% |  |
| ADAUSDT | 10% | 12% | 0% | 25% |  |
| BNBUSDT | 10% | 7% | 0% | 17% |  |
| INJUSDT | 10% | 11% | 0% | 22% |  |
| BCHUSDT | 10% | 8% | 0% | 20% |  |
| LINKUSDT | 10% | 13% | 0% | 21% |  |
| DOTUSDT | 10% | 8% | 0% | 20% |  |
| ATOMUSDT | 9% | 9% | 22% | 0% |  |
| AVAXUSDT | 9% | 7% | 0% | 19% |  |
| APTUSDT | 9% | 15% | 0% | 26% |  |
| XRPUSDT | 9% | 10% | 0% | 18% |  |
| BTCUSDT | 8% | 8% | 23% | 0% |  |
| DOGEUSDT | 7% | 13% | 22% | 0% |  |
| ARBUSDT | 7% | 16% | 0% | 24% |  |
| HBARUSDT | 7% | 14% | 0% | 26% |  |
| XLMUSDT | 7% | 8% | 0% | 15% |  |
| 1000PEPEUSDT | 6% | 16% | 19% | 0% |  |
