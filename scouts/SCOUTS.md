# UpScout / DownScout (hourly candles, 24-hour horizon) — forward record

Updated 2026-12-29 06:01 UTC. Predictions so far: 7189; scored (horizon passed): 6468. Current models trained to 2026-12-01; historical rows may use earlier models. Every prediction is written before its outcome is known. Information only: no bot trades these.

| Scout | forward AUC | flagged calls | hit rate when flagged | base rate | paper P&L of flags after costs |
|---|---|---|---|---|---|
| UpScout | 0.583 | 53 | 15.1% | 6.1% | +3 bp/trade |
| DownScout | 0.687 | 94 | 9.6% | 18.5% | -136 bp/trade |

Skill is real only if forward AUC stays above 0.55 and flagged hit rates stay above the base rate over hundreds of scored calls (history: UpScout AUC 0.61, DownScout 0.57 in 2025–26).

## What it said, and what came

| Scout | it said | it came | scored |
|---|---|---|---|
| UpScout | up to 10% | 2.7% | 1879 |
| UpScout | 10% to 20% | 7.5% | 3785 |
| UpScout | 20% to 30% | 7.1% | 771 |
| DownScout | up to 10% | 7.8% | 2347 |
| DownScout | 10% to 20% | 23.8% | 3485 |
| DownScout | 20% to 30% | 32.4% | 568 |

## Latest call (2026-12-29T05:00 UTC)

| coin | says up move 24h | says down move 24h | says trend turns up | says trend turns down | flags |
|---|---|---|---|---|---|
| LTCUSDT | 32% | 16% | 36% | 0% | UP |
| TRXUSDT | 30% | 17% | 0% | 23% | UP |
| ETCUSDT | 22% | 16% | 0% | 24% |  |
| SEIUSDT | 22% | 14% | 0% | 23% |  |
| DOTUSDT | 22% | 13% | 0% | 21% |  |
| ATOMUSDT | 21% | 15% | 0% | 21% |  |
| LINKUSDT | 21% | 14% | 0% | 23% |  |
| APTUSDT | 21% | 14% | 0% | 23% |  |
| XLMUSDT | 21% | 14% | 0% | 24% |  |
| AVAXUSDT | 20% | 15% | 0% | 24% |  |
| ADAUSDT | 20% | 15% | 0% | 24% |  |
| FILUSDT | 20% | 13% | 0% | 24% |  |
| SOLUSDT | 19% | 16% | 0% | 28% |  |
| 1000PEPEUSDT | 19% | 15% | 0% | 27% |  |
| WIFUSDT | 19% | 13% | 0% | 23% |  |
| DOGEUSDT | 19% | 15% | 0% | 24% |  |
| BNBUSDT | 19% | 17% | 0% | 29% |  |
| XRPUSDT | 18% | 14% | 0% | 23% |  |
| SUIUSDT | 18% | 14% | 0% | 24% |  |
| AAVEUSDT | 18% | 14% | 0% | 27% |  |
| ETHUSDT | 18% | 17% | 0% | 26% |  |
| HBARUSDT | 17% | 14% | 0% | 23% |  |
| BCHUSDT | 17% | 16% | 0% | 27% |  |
| TIAUSDT | 17% | 12% | 0% | 23% |  |
| UNIUSDT | 17% | 14% | 0% | 26% |  |
| ARBUSDT | 17% | 13% | 0% | 23% |  |
| OPUSDT | 16% | 13% | 0% | 25% |  |
| INJUSDT | 16% | 14% | 0% | 28% |  |
| BTCUSDT | 15% | 18% | 0% | 30% |  |
| NEARUSDT | 14% | 12% | 0% | 23% |  |
