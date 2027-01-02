# UpScout / DownScout (hourly candles, 24-hour horizon) — forward record

Updated 2027-01-02 08:01 UTC. Predictions so far: 10129; scored (horizon passed): 9408. Current models trained to 2026-12-01; historical rows may use earlier models. Every prediction is written before its outcome is known. Information only: no bot trades these.

| Scout | forward AUC | flagged calls | hit rate when flagged | base rate | paper P&L of flags after costs |
|---|---|---|---|---|---|
| UpScout | 0.605 | 121 | 21.5% | 9.3% | -9 bp/trade |
| DownScout | 0.615 | 95 | 9.5% | 18.2% | -138 bp/trade |

Skill is real only if forward AUC stays above 0.55 and flagged hit rates stay above the base rate over hundreds of scored calls (history: UpScout AUC 0.61, DownScout 0.57 in 2025–26).

## What it said, and what came

| Scout | it said | it came | scored |
|---|---|---|---|
| UpScout | up to 10% | 2.7% | 2025 |
| UpScout | 10% to 20% | 10.7% | 5733 |
| UpScout | 20% to 30% | 12.2% | 1577 |
| DownScout | up to 10% | 7.9% | 2356 |
| DownScout | 10% to 20% | 20.9% | 6215 |
| DownScout | 20% to 30% | 29.0% | 769 |

## Latest call (2027-01-02T07:00 UTC)

| coin | says up move 24h | says down move 24h | says trend turns up | says trend turns down | flags |
|---|---|---|---|---|---|
| 1000PEPEUSDT | 21% | 21% | 31% | 0% |  |
| TRXUSDT | 17% | 18% | 30% | 0% |  |
| INJUSDT | 16% | 19% | 25% | 0% |  |
| HBARUSDT | 15% | 16% | 32% | 0% |  |
| ADAUSDT | 15% | 17% | 27% | 0% |  |
| UNIUSDT | 15% | 10% | 26% | 0% |  |
| XRPUSDT | 14% | 14% | 31% | 0% |  |
| BCHUSDT | 14% | 14% | 26% | 0% |  |
| ETHUSDT | 13% | 11% | 26% | 0% |  |
| SUIUSDT | 13% | 17% | 26% | 0% |  |
| DOTUSDT | 13% | 16% | 27% | 0% |  |
| FILUSDT | 13% | 15% | 25% | 0% |  |
| NEARUSDT | 13% | 9% | 29% | 0% |  |
| LINKUSDT | 12% | 16% | 26% | 0% |  |
| ARBUSDT | 12% | 14% | 35% | 0% |  |
| APTUSDT | 12% | 20% | 27% | 0% |  |
| AVAXUSDT | 12% | 16% | 29% | 0% |  |
| SOLUSDT | 11% | 14% | 26% | 0% |  |
| LTCUSDT | 11% | 12% | 30% | 0% |  |
| DOGEUSDT | 10% | 15% | 25% | 0% |  |
| BTCUSDT | 10% | 13% | 24% | 0% |  |
| SEIUSDT | 10% | 12% | 25% | 0% |  |
| XLMUSDT | 10% | 12% | 30% | 0% |  |
| OPUSDT | 9% | 15% | 25% | 0% |  |
| ATOMUSDT | 9% | 17% | 14% | 0% |  |
| TIAUSDT | 9% | 12% | 24% | 0% |  |
| BNBUSDT | 9% | 11% | 24% | 0% |  |
| ETCUSDT | 8% | 12% | 26% | 0% |  |
| AAVEUSDT | 8% | 9% | 21% | 0% |  |
| WIFUSDT | 6% | 16% | 21% | 0% |  |
