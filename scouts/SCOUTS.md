# UpScout / DownScout (hourly candles, 24-hour horizon) — forward record

Updated 2027-01-01 03:01 UTC. Predictions so far: 9259; scored (horizon passed): 8538. Current models trained to 2026-12-01; historical rows may use earlier models. Every prediction is written before its outcome is known. Information only: no bot trades these.

| Scout | forward AUC | flagged calls | hit rate when flagged | base rate | paper P&L of flags after costs |
|---|---|---|---|---|---|
| UpScout | 0.620 | 103 | 25.2% | 9.9% | +52 bp/trade |
| DownScout | 0.639 | 94 | 9.6% | 15.5% | -136 bp/trade |

Skill is real only if forward AUC stays above 0.55 and flagged hit rates stay above the base rate over hundreds of scored calls (history: UpScout AUC 0.61, DownScout 0.57 in 2025–26).

## What it said, and what came

| Scout | it said | it came | scored |
|---|---|---|---|
| UpScout | up to 10% | 2.7% | 1879 |
| UpScout | 10% to 20% | 11.3% | 5209 |
| UpScout | 20% to 30% | 13.8% | 1389 |
| DownScout | up to 10% | 7.8% | 2352 |
| DownScout | 10% to 20% | 17.2% | 5479 |
| DownScout | 20% to 30% | 30.2% | 639 |

## Latest call (2027-01-01T02:00 UTC)

| coin | says up move 24h | says down move 24h | says trend turns up | says trend turns down | flags |
|---|---|---|---|---|---|
| FILUSDT | 22% | 19% | 22% | 0% |  |
| TRXUSDT | 19% | 14% | 34% | 0% |  |
| UNIUSDT | 17% | 13% | 26% | 0% |  |
| ATOMUSDT | 15% | 16% | 27% | 0% |  |
| NEARUSDT | 15% | 11% | 26% | 0% |  |
| ETHUSDT | 14% | 13% | 28% | 0% |  |
| TIAUSDT | 13% | 16% | 25% | 0% |  |
| WIFUSDT | 13% | 14% | 22% | 0% |  |
| BNBUSDT | 13% | 15% | 24% | 0% |  |
| SEIUSDT | 12% | 17% | 26% | 0% |  |
| AAVEUSDT | 12% | 15% | 21% | 0% |  |
| BCHUSDT | 12% | 14% | 22% | 0% |  |
| BTCUSDT | 11% | 13% | 25% | 0% |  |
| SOLUSDT | 11% | 15% | 25% | 0% |  |
| SUIUSDT | 9% | 16% | 19% | 0% |  |
| LTCUSDT | 9% | 15% | 21% | 0% |  |
| XLMUSDT | 9% | 22% | 20% | 0% |  |
| INJUSDT | 9% | 13% | 18% | 0% |  |
| ADAUSDT | 8% | 14% | 19% | 0% |  |
| DOGEUSDT | 8% | 16% | 19% | 0% |  |
| ETCUSDT | 8% | 17% | 19% | 0% |  |
| AVAXUSDT | 8% | 19% | 19% | 0% |  |
| DOTUSDT | 8% | 15% | 18% | 0% |  |
| ARBUSDT | 8% | 23% | 16% | 0% |  |
| XRPUSDT | 7% | 18% | 19% | 0% |  |
| HBARUSDT | 7% | 25% | 15% | 0% |  |
| LINKUSDT | 7% | 17% | 17% | 0% |  |
| 1000PEPEUSDT | 7% | 15% | 12% | 0% |  |
| OPUSDT | 7% | 14% | 16% | 0% |  |
| APTUSDT | 6% | 17% | 16% | 0% |  |
