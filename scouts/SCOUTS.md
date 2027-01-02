# UpScout / DownScout (hourly candles, 24-hour horizon) — forward record

Updated 2027-01-02 01:01 UTC. Predictions so far: 9919; scored (horizon passed): 9198. Current models trained to 2026-12-01; historical rows may use earlier models. Every prediction is written before its outcome is known. Information only: no bot trades these.

| Scout | forward AUC | flagged calls | hit rate when flagged | base rate | paper P&L of flags after costs |
|---|---|---|---|---|---|
| UpScout | 0.599 | 121 | 21.5% | 9.5% | -9 bp/trade |
| DownScout | 0.620 | 95 | 9.5% | 16.7% | -138 bp/trade |

Skill is real only if forward AUC stays above 0.55 and flagged hit rates stay above the base rate over hundreds of scored calls (history: UpScout AUC 0.61, DownScout 0.57 in 2025–26).

## What it said, and what came

| Scout | it said | it came | scored |
|---|---|---|---|
| UpScout | up to 10% | 2.8% | 1908 |
| UpScout | 10% to 20% | 10.9% | 5642 |
| UpScout | 20% to 30% | 12.2% | 1575 |
| DownScout | up to 10% | 7.8% | 2352 |
| DownScout | 10% to 20% | 18.9% | 6029 |
| DownScout | 20% to 30% | 27.5% | 749 |

## Latest call (2027-01-02T00:00 UTC)

| coin | says up move 24h | says down move 24h | says trend turns up | says trend turns down | flags |
|---|---|---|---|---|---|
| ARBUSDT | 29% | 19% | 51% | 0% | UP TURN↑ |
| XRPUSDT | 24% | 17% | 34% | 0% |  |
| ATOMUSDT | 21% | 17% | 37% | 0% |  |
| BTCUSDT | 21% | 14% | 34% | 0% |  |
| DOGEUSDT | 21% | 18% | 43% | 0% | TURN↑ |
| APTUSDT | 21% | 22% | 39% | 0% |  |
| ETCUSDT | 21% | 19% | 35% | 0% |  |
| FILUSDT | 21% | 15% | 36% | 0% |  |
| INJUSDT | 20% | 17% | 37% | 0% |  |
| BCHUSDT | 19% | 13% | 34% | 0% |  |
| ADAUSDT | 19% | 19% | 34% | 0% |  |
| NEARUSDT | 19% | 11% | 29% | 0% |  |
| HBARUSDT | 19% | 19% | 33% | 0% |  |
| BNBUSDT | 19% | 16% | 32% | 0% |  |
| AVAXUSDT | 19% | 19% | 34% | 0% |  |
| SOLUSDT | 18% | 15% | 32% | 0% |  |
| XLMUSDT | 18% | 18% | 37% | 0% |  |
| SUIUSDT | 17% | 18% | 34% | 0% |  |
| TRXUSDT | 17% | 14% | 35% | 0% |  |
| SEIUSDT | 17% | 18% | 33% | 0% |  |
| DOTUSDT | 17% | 19% | 34% | 0% |  |
| ETHUSDT | 17% | 12% | 34% | 0% |  |
| LINKUSDT | 17% | 18% | 33% | 0% |  |
| UNIUSDT | 17% | 11% | 35% | 0% |  |
| TIAUSDT | 17% | 14% | 36% | 0% |  |
| LTCUSDT | 16% | 16% | 31% | 0% |  |
| 1000PEPEUSDT | 16% | 20% | 36% | 0% |  |
| OPUSDT | 15% | 15% | 31% | 0% |  |
| AAVEUSDT | 15% | 12% | 31% | 0% |  |
| WIFUSDT | 15% | 14% | 32% | 0% |  |
