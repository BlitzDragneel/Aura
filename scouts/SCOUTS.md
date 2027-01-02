# UpScout / DownScout (hourly candles, 24-hour horizon) — forward record

Updated 2027-01-02 03:01 UTC. Predictions so far: 9979; scored (horizon passed): 9258. Current models trained to 2026-12-01; historical rows may use earlier models. Every prediction is written before its outcome is known. Information only: no bot trades these.

| Scout | forward AUC | flagged calls | hit rate when flagged | base rate | paper P&L of flags after costs |
|---|---|---|---|---|---|
| UpScout | 0.600 | 121 | 21.5% | 9.5% | -9 bp/trade |
| DownScout | 0.622 | 95 | 9.5% | 17.1% | -138 bp/trade |

Skill is real only if forward AUC stays above 0.55 and flagged hit rates stay above the base rate over hundreds of scored calls (history: UpScout AUC 0.61, DownScout 0.57 in 2025–26).

## What it said, and what came

| Scout | it said | it came | scored |
|---|---|---|---|
| UpScout | up to 10% | 2.8% | 1947 |
| UpScout | 10% to 20% | 10.8% | 5662 |
| UpScout | 20% to 30% | 12.2% | 1576 |
| DownScout | up to 10% | 7.8% | 2352 |
| DownScout | 10% to 20% | 19.4% | 6079 |
| DownScout | 20% to 30% | 28.3% | 759 |

## Latest call (2027-01-02T02:00 UTC)

| coin | says up move 24h | says down move 24h | says trend turns up | says trend turns down | flags |
|---|---|---|---|---|---|
| ARBUSDT | 20% | 19% | 47% | 0% | TURN↑ |
| TRXUSDT | 18% | 18% | 35% | 0% |  |
| NEARUSDT | 17% | 12% | 35% | 0% |  |
| DOGEUSDT | 16% | 17% | 35% | 0% |  |
| ATOMUSDT | 16% | 18% | 30% | 0% |  |
| ETCUSDT | 16% | 18% | 35% | 0% |  |
| XRPUSDT | 15% | 18% | 35% | 0% |  |
| AVAXUSDT | 15% | 19% | 37% | 0% |  |
| XLMUSDT | 15% | 19% | 33% | 0% |  |
| APTUSDT | 15% | 20% | 37% | 0% |  |
| BCHUSDT | 14% | 16% | 32% | 0% |  |
| FILUSDT | 14% | 16% | 25% | 0% |  |
| UNIUSDT | 14% | 12% | 29% | 0% |  |
| ADAUSDT | 13% | 19% | 28% | 0% |  |
| 1000PEPEUSDT | 13% | 20% | 30% | 0% |  |
| LTCUSDT | 13% | 18% | 29% | 0% |  |
| DOTUSDT | 13% | 18% | 33% | 0% |  |
| BTCUSDT | 13% | 15% | 29% | 0% |  |
| BNBUSDT | 12% | 14% | 29% | 0% |  |
| ETHUSDT | 12% | 11% | 27% | 0% |  |
| INJUSDT | 12% | 17% | 34% | 0% |  |
| SUIUSDT | 12% | 19% | 32% | 0% |  |
| SOLUSDT | 12% | 16% | 28% | 0% |  |
| SEIUSDT | 12% | 18% | 33% | 0% |  |
| LINKUSDT | 12% | 16% | 28% | 0% |  |
| TIAUSDT | 12% | 14% | 30% | 0% |  |
| AAVEUSDT | 12% | 12% | 27% | 0% |  |
| HBARUSDT | 12% | 17% | 31% | 0% |  |
| OPUSDT | 11% | 17% | 31% | 0% |  |
| WIFUSDT | 10% | 18% | 31% | 0% |  |
