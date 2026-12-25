# Fast scouts (15-minute candles, 4-hour horizon) — forward record

Updated 2026-12-25 11:01 UTC. Predictions so far: 4751; scored (horizon passed): 4601. Current models trained to 2026-11-03; historical rows may use earlier models. Every prediction is written before its outcome is known. Information only: no bot trades these.


Prospective paper markouts: prospective_fastup_summary.json (separate hashed model cohorts; no real fills).
| Scout | forward AUC | flagged calls | hit rate when flagged | base rate | paper P&L of flags after costs |
|---|---|---|---|---|---|
| UpScout | 0.618 | 82 | 46.3% | 13.4% | +73 bp/trade |
| DownScout | 0.641 | 87 | 33.3% | 16.1% | -55 bp/trade |

Skill is real only if forward AUC stays above 0.55 and flagged hit rates stay above the base rate over hundreds of scored calls (history: UpScout AUC 0.61, DownScout 0.57 in 2025–26).

## Latest call (2026-12-25T10:45 UTC)

| coin | P(up move 4h) | P(down move 4h) | P(trend turns up) | P(trend turns down) | flags |
|---|---|---|---|---|---|
| 1000PEPEUSDT | 20% | 23% | 0% | 34% |  |
| AAVEUSDT | 18% | 20% | 0% | 32% |  |
| ETCUSDT | 17% | 21% | 0% | 35% |  |
| ETHUSDT | 17% | 20% | 0% | 33% |  |
| BTCUSDT | 17% | 18% | 0% | 31% |  |
| BNBUSDT | 17% | 19% | 0% | 32% |  |
| BCHUSDT | 17% | 19% | 0% | 33% |  |
| WIFUSDT | 16% | 17% | 0% | 32% |  |
| SUIUSDT | 16% | 18% | 0% | 32% |  |
| AVAXUSDT | 16% | 16% | 0% | 29% |  |
| XRPUSDT | 15% | 17% | 0% | 29% |  |
| TRXUSDT | 15% | 14% | 0% | 20% |  |
| SOLUSDT | 15% | 17% | 0% | 32% |  |
| SEIUSDT | 15% | 17% | 0% | 30% |  |
| LINKUSDT | 15% | 17% | 0% | 33% |  |
| LTCUSDT | 15% | 16% | 0% | 26% |  |
| DOGEUSDT | 15% | 17% | 0% | 33% |  |
| XLMUSDT | 15% | 17% | 0% | 25% |  |
| UNIUSDT | 14% | 16% | 0% | 30% |  |
| TIAUSDT | 14% | 17% | 0% | 31% |  |
| DOTUSDT | 14% | 16% | 0% | 31% |  |
| INJUSDT | 14% | 16% | 0% | 31% |  |
| APTUSDT | 14% | 18% | 0% | 31% |  |
| ATOMUSDT | 14% | 13% | 0% | 25% |  |
| FILUSDT | 14% | 17% | 0% | 33% |  |
| ADAUSDT | 14% | 17% | 0% | 29% |  |
| HBARUSDT | 13% | 14% | 0% | 25% |  |
| NEARUSDT | 13% | 14% | 0% | 26% |  |
| OPUSDT | 13% | 16% | 0% | 25% |  |
| ARBUSDT | 12% | 17% | 0% | 34% |  |
