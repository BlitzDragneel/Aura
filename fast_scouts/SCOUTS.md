# Fast scouts (15-minute candles, 4-hour horizon) — forward record

Updated 2026-12-25 12:01 UTC. Predictions so far: 4781; scored (horizon passed): 4631. Current models trained to 2026-11-03; historical rows may use earlier models. Every prediction is written before its outcome is known. Information only: no bot trades these.


Prospective paper markouts: prospective_fastup_summary.json (separate hashed model cohorts; no real fills).
| Scout | forward AUC | flagged calls | hit rate when flagged | base rate | paper P&L of flags after costs |
|---|---|---|---|---|---|
| UpScout | 0.618 | 82 | 46.3% | 13.4% | +73 bp/trade |
| DownScout | 0.641 | 87 | 33.3% | 16.0% | -55 bp/trade |

Skill is real only if forward AUC stays above 0.55 and flagged hit rates stay above the base rate over hundreds of scored calls (history: UpScout AUC 0.61, DownScout 0.57 in 2025–26).

## Latest call (2026-12-25T11:45 UTC)

| coin | P(up move 4h) | P(down move 4h) | P(trend turns up) | P(trend turns down) | flags |
|---|---|---|---|---|---|
| AAVEUSDT | 20% | 22% | 0% | 35% |  |
| XRPUSDT | 19% | 18% | 0% | 34% |  |
| ETHUSDT | 19% | 19% | 0% | 34% |  |
| BTCUSDT | 19% | 18% | 0% | 33% |  |
| SOLUSDT | 18% | 17% | 0% | 31% |  |
| BNBUSDT | 17% | 18% | 0% | 30% |  |
| 1000PEPEUSDT | 17% | 19% | 0% | 32% |  |
| FILUSDT | 17% | 18% | 0% | 34% |  |
| AVAXUSDT | 17% | 18% | 0% | 30% |  |
| DOGEUSDT | 17% | 18% | 0% | 35% |  |
| TIAUSDT | 17% | 17% | 0% | 32% |  |
| SEIUSDT | 17% | 17% | 0% | 29% |  |
| LINKUSDT | 16% | 18% | 0% | 32% |  |
| BCHUSDT | 16% | 18% | 0% | 32% |  |
| ETCUSDT | 16% | 19% | 0% | 33% |  |
| WIFUSDT | 16% | 18% | 0% | 33% |  |
| DOTUSDT | 16% | 19% | 0% | 34% |  |
| SUIUSDT | 16% | 17% | 0% | 31% |  |
| ATOMUSDT | 16% | 16% | 24% | 0% |  |
| HBARUSDT | 16% | 19% | 0% | 31% |  |
| UNIUSDT | 16% | 17% | 0% | 32% |  |
| LTCUSDT | 15% | 17% | 26% | 0% |  |
| APTUSDT | 15% | 18% | 0% | 23% |  |
| ADAUSDT | 15% | 18% | 0% | 31% |  |
| INJUSDT | 15% | 16% | 0% | 32% |  |
| XLMUSDT | 15% | 16% | 26% | 0% |  |
| OPUSDT | 14% | 18% | 24% | 0% |  |
| NEARUSDT | 14% | 15% | 24% | 0% |  |
| TRXUSDT | 13% | 16% | 0% | 20% |  |
| ARBUSDT | 13% | 18% | 0% | 34% |  |
