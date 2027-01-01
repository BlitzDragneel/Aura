# UpScout / DownScout (hourly candles, 24-hour horizon) — forward record

Updated 2027-01-01 02:01 UTC. Predictions so far: 9229; scored (horizon passed): 8508. Current models trained to 2026-12-01; historical rows may use earlier models. Every prediction is written before its outcome is known. Information only: no bot trades these.

| Scout | forward AUC | flagged calls | hit rate when flagged | base rate | paper P&L of flags after costs |
|---|---|---|---|---|---|
| UpScout | 0.622 | 103 | 25.2% | 9.9% | +52 bp/trade |
| DownScout | 0.641 | 94 | 9.6% | 15.3% | -136 bp/trade |

Skill is real only if forward AUC stays above 0.55 and flagged hit rates stay above the base rate over hundreds of scored calls (history: UpScout AUC 0.61, DownScout 0.57 in 2025–26).

## What it said, and what came

| Scout | it said | it came | scored |
|---|---|---|---|
| UpScout | up to 10% | 2.7% | 1879 |
| UpScout | 10% to 20% | 11.3% | 5197 |
| UpScout | 20% to 30% | 14.0% | 1371 |
| DownScout | up to 10% | 7.8% | 2352 |
| DownScout | 10% to 20% | 16.9% | 5449 |
| DownScout | 20% to 30% | 30.2% | 639 |

## Latest call (2027-01-01T01:00 UTC)

| coin | says up move 24h | says down move 24h | says trend turns up | says trend turns down | flags |
|---|---|---|---|---|---|
| TRXUSDT | 20% | 15% | 33% | 0% |  |
| NEARUSDT | 16% | 12% | 28% | 0% |  |
| FILUSDT | 15% | 16% | 30% | 0% |  |
| UNIUSDT | 14% | 11% | 27% | 0% |  |
| ATOMUSDT | 12% | 18% | 28% | 0% |  |
| ETHUSDT | 12% | 13% | 27% | 0% |  |
| BNBUSDT | 11% | 13% | 23% | 0% |  |
| AAVEUSDT | 10% | 14% | 19% | 0% |  |
| BTCUSDT | 10% | 12% | 24% | 0% |  |
| WIFUSDT | 10% | 13% | 20% | 0% |  |
| TIAUSDT | 9% | 13% | 21% | 0% |  |
| SEIUSDT | 9% | 15% | 24% | 0% |  |
| INJUSDT | 9% | 14% | 20% | 0% |  |
| SOLUSDT | 9% | 13% | 22% | 0% |  |
| XLMUSDT | 8% | 25% | 22% | 0% |  |
| LTCUSDT | 8% | 15% | 21% | 0% |  |
| BCHUSDT | 8% | 13% | 21% | 0% |  |
| XRPUSDT | 8% | 21% | 19% | 0% |  |
| ADAUSDT | 8% | 15% | 23% | 0% |  |
| SUIUSDT | 8% | 16% | 22% | 0% |  |
| ETCUSDT | 8% | 17% | 20% | 0% |  |
| LINKUSDT | 7% | 20% | 21% | 0% |  |
| DOTUSDT | 7% | 17% | 19% | 0% |  |
| AVAXUSDT | 7% | 20% | 20% | 0% |  |
| DOGEUSDT | 7% | 17% | 19% | 0% |  |
| 1000PEPEUSDT | 7% | 17% | 16% | 0% |  |
| ARBUSDT | 6% | 23% | 18% | 0% |  |
| APTUSDT | 6% | 21% | 18% | 0% |  |
| OPUSDT | 6% | 13% | 18% | 0% |  |
| HBARUSDT | 6% | 26% | 18% | 0% |  |
