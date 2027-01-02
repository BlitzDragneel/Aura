# UpScout / DownScout (hourly candles, 24-hour horizon) — forward record

Updated 2027-01-02 00:01 UTC. Predictions so far: 9889; scored (horizon passed): 9168. Current models trained to 2026-12-01; historical rows may use earlier models. Every prediction is written before its outcome is known. Information only: no bot trades these.

| Scout | forward AUC | flagged calls | hit rate when flagged | base rate | paper P&L of flags after costs |
|---|---|---|---|---|---|
| UpScout | 0.598 | 121 | 21.5% | 9.6% | -9 bp/trade |
| DownScout | 0.620 | 95 | 9.5% | 16.4% | -138 bp/trade |

Skill is real only if forward AUC stays above 0.55 and flagged hit rates stay above the base rate over hundreds of scored calls (history: UpScout AUC 0.61, DownScout 0.57 in 2025–26).

## What it said, and what came

| Scout | it said | it came | scored |
|---|---|---|---|
| UpScout | up to 10% | 2.9% | 1889 |
| UpScout | 10% to 20% | 10.9% | 5631 |
| UpScout | 20% to 30% | 12.2% | 1575 |
| DownScout | up to 10% | 7.8% | 2352 |
| DownScout | 10% to 20% | 18.6% | 6001 |
| DownScout | 20% to 30% | 27.3% | 747 |

## Latest call (2027-01-01T23:00 UTC)

| coin | says up move 24h | says down move 24h | says trend turns up | says trend turns down | flags |
|---|---|---|---|---|---|
| NEARUSDT | 18% | 14% | 0% | 24% |  |
| TRXUSDT | 15% | 17% | 34% | 0% |  |
| DOGEUSDT | 13% | 21% | 33% | 0% |  |
| BTCUSDT | 12% | 15% | 29% | 0% |  |
| XRPUSDT | 12% | 18% | 28% | 0% |  |
| BNBUSDT | 12% | 18% | 27% | 0% |  |
| XLMUSDT | 11% | 17% | 28% | 0% |  |
| ARBUSDT | 11% | 20% | 37% | 0% |  |
| BCHUSDT | 11% | 11% | 26% | 0% |  |
| ETHUSDT | 11% | 14% | 27% | 0% |  |
| UNIUSDT | 11% | 9% | 24% | 0% |  |
| SOLUSDT | 10% | 15% | 25% | 0% |  |
| ADAUSDT | 10% | 19% | 27% | 0% |  |
| LTCUSDT | 10% | 17% | 0% | 26% |  |
| APTUSDT | 10% | 22% | 31% | 0% |  |
| TIAUSDT | 10% | 14% | 29% | 0% |  |
| LINKUSDT | 9% | 21% | 25% | 0% |  |
| HBARUSDT | 9% | 17% | 27% | 0% |  |
| ATOMUSDT | 9% | 20% | 31% | 0% |  |
| INJUSDT | 9% | 21% | 29% | 0% |  |
| AVAXUSDT | 9% | 23% | 28% | 0% |  |
| SUIUSDT | 9% | 17% | 24% | 0% |  |
| ETCUSDT | 9% | 21% | 28% | 0% |  |
| DOTUSDT | 9% | 22% | 28% | 0% |  |
| SEIUSDT | 9% | 16% | 28% | 0% |  |
| AAVEUSDT | 8% | 13% | 25% | 0% |  |
| OPUSDT | 8% | 14% | 25% | 0% |  |
| FILUSDT | 8% | 14% | 27% | 0% |  |
| 1000PEPEUSDT | 8% | 23% | 30% | 0% |  |
| WIFUSDT | 8% | 14% | 24% | 0% |  |
