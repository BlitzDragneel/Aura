# UpScout / DownScout (hourly candles, 24-hour horizon) — forward record

Updated 2027-01-02 10:01 UTC. Predictions so far: 10189; scored (horizon passed): 9468. Current models trained to 2026-12-01; historical rows may use earlier models. Every prediction is written before its outcome is known. Information only: no bot trades these.

| Scout | forward AUC | flagged calls | hit rate when flagged | base rate | paper P&L of flags after costs |
|---|---|---|---|---|---|
| UpScout | 0.606 | 121 | 21.5% | 9.3% | -9 bp/trade |
| DownScout | 0.614 | 95 | 9.5% | 18.7% | -138 bp/trade |

Skill is real only if forward AUC stays above 0.55 and flagged hit rates stay above the base rate over hundreds of scored calls (history: UpScout AUC 0.61, DownScout 0.57 in 2025–26).

## What it said, and what came

| Scout | it said | it came | scored |
|---|---|---|---|
| UpScout | up to 10% | 2.6% | 2044 |
| UpScout | 10% to 20% | 10.6% | 5771 |
| UpScout | 20% to 30% | 12.2% | 1580 |
| DownScout | up to 10% | 8.1% | 2359 |
| DownScout | 10% to 20% | 21.6% | 6270 |
| DownScout | 20% to 30% | 29.2% | 771 |

## Latest call (2027-01-02T09:00 UTC)

| coin | says up move 24h | says down move 24h | says trend turns up | says trend turns down | flags |
|---|---|---|---|---|---|
| ADAUSDT | 15% | 18% | 24% | 0% |  |
| NEARUSDT | 13% | 12% | 26% | 0% |  |
| TRXUSDT | 12% | 19% | 22% | 0% |  |
| UNIUSDT | 11% | 14% | 23% | 0% |  |
| XRPUSDT | 9% | 15% | 24% | 0% |  |
| ETHUSDT | 9% | 12% | 20% | 0% |  |
| SUIUSDT | 8% | 19% | 19% | 0% |  |
| AVAXUSDT | 8% | 17% | 23% | 0% |  |
| ARBUSDT | 8% | 16% | 24% | 0% |  |
| 1000PEPEUSDT | 8% | 24% | 16% | 0% |  |
| XLMUSDT | 8% | 15% | 25% | 0% |  |
| SEIUSDT | 8% | 17% | 19% | 0% |  |
| INJUSDT | 7% | 20% | 18% | 0% |  |
| HBARUSDT | 7% | 15% | 20% | 0% |  |
| OPUSDT | 7% | 16% | 18% | 0% |  |
| TIAUSDT | 7% | 14% | 17% | 0% |  |
| ATOMUSDT | 7% | 18% | 10% | 0% |  |
| SOLUSDT | 7% | 15% | 19% | 0% |  |
| BCHUSDT | 7% | 17% | 19% | 0% |  |
| APTUSDT | 7% | 20% | 19% | 0% |  |
| FILUSDT | 7% | 15% | 17% | 0% |  |
| ETCUSDT | 6% | 15% | 21% | 0% |  |
| AAVEUSDT | 6% | 13% | 15% | 0% |  |
| LINKUSDT | 6% | 14% | 21% | 0% |  |
| BTCUSDT | 6% | 13% | 17% | 0% |  |
| BNBUSDT | 6% | 15% | 15% | 0% |  |
| LTCUSDT | 6% | 13% | 21% | 0% |  |
| DOTUSDT | 6% | 16% | 16% | 0% |  |
| DOGEUSDT | 6% | 17% | 15% | 0% |  |
| WIFUSDT | 5% | 16% | 15% | 0% |  |
