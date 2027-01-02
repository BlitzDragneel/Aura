# UpScout / DownScout (hourly candles, 24-hour horizon) — forward record

Updated 2027-01-02 12:01 UTC. Predictions so far: 10249; scored (horizon passed): 9528. Current models trained to 2026-12-31; historical rows may use earlier models. Every prediction is written before its outcome is known. Information only: no bot trades these.

| Scout | forward AUC | flagged calls | hit rate when flagged | base rate | paper P&L of flags after costs |
|---|---|---|---|---|---|
| UpScout | 0.606 | 121 | 21.5% | 9.2% | -9 bp/trade |
| DownScout | 0.615 | 95 | 9.5% | 19.2% | -138 bp/trade |

Skill is real only if forward AUC stays above 0.55 and flagged hit rates stay above the base rate over hundreds of scored calls (history: UpScout AUC 0.61, DownScout 0.57 in 2025–26).

## What it said, and what came

| Scout | it said | it came | scored |
|---|---|---|---|
| UpScout | up to 10% | 2.6% | 2055 |
| UpScout | 10% to 20% | 10.6% | 5815 |
| UpScout | 20% to 30% | 12.1% | 1585 |
| DownScout | up to 10% | 8.1% | 2361 |
| DownScout | 10% to 20% | 22.3% | 6323 |
| DownScout | 20% to 30% | 29.6% | 776 |

## Latest call (2027-01-02T11:00 UTC)

| coin | says up move 24h | says down move 24h | says trend turns up | says trend turns down | flags |
|---|---|---|---|---|---|
| NEARUSDT | 12% | 9% | 22% | 0% |  |
| TRXUSDT | 9% | 13% | 20% | 0% |  |
| ADAUSDT | 8% | 15% | 21% | 0% |  |
| UNIUSDT | 7% | 10% | 19% | 0% |  |
| ETHUSDT | 7% | 11% | 14% | 0% |  |
| XRPUSDT | 7% | 10% | 20% | 0% |  |
| ARBUSDT | 7% | 13% | 17% | 0% |  |
| ATOMUSDT | 7% | 12% | 13% | 0% |  |
| AVAXUSDT | 6% | 12% | 21% | 0% |  |
| XLMUSDT | 6% | 10% | 23% | 0% |  |
| BNBUSDT | 6% | 10% | 18% | 0% |  |
| ETCUSDT | 6% | 12% | 16% | 0% |  |
| SUIUSDT | 6% | 13% | 14% | 0% |  |
| APTUSDT | 6% | 14% | 15% | 0% |  |
| DOGEUSDT | 6% | 10% | 15% | 0% |  |
| INJUSDT | 6% | 15% | 16% | 0% |  |
| LINKUSDT | 6% | 11% | 14% | 0% |  |
| BTCUSDT | 6% | 10% | 15% | 0% |  |
| BCHUSDT | 6% | 9% | 16% | 0% |  |
| DOTUSDT | 5% | 12% | 14% | 0% |  |
| SOLUSDT | 5% | 10% | 14% | 0% |  |
| LTCUSDT | 5% | 10% | 19% | 0% |  |
| SEIUSDT | 5% | 12% | 13% | 0% |  |
| 1000PEPEUSDT | 5% | 14% | 12% | 0% |  |
| OPUSDT | 5% | 15% | 14% | 0% |  |
| AAVEUSDT | 5% | 7% | 16% | 0% |  |
| HBARUSDT | 5% | 9% | 14% | 0% |  |
| TIAUSDT | 5% | 12% | 13% | 0% |  |
| FILUSDT | 5% | 10% | 16% | 0% |  |
| WIFUSDT | 4% | 11% | 12% | 0% |  |
