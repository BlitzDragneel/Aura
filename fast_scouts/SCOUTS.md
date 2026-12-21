# Fast scouts (15-minute candles, 4-hour horizon) — forward record

Updated 2026-12-21 00:40 UTC. Predictions so far: 3712; scored (horizon passed): 3654. Current models trained to 2026-11-03; historical rows may use earlier models. Every prediction is written before its outcome is known. Information only: no bot trades these.


Prospective paper markouts: prospective_fastup_summary.json (separate hashed model cohorts; no real fills).
| Scout | forward AUC | flagged calls | hit rate when flagged | base rate | paper P&L of flags after costs |
|---|---|---|---|---|---|
| UpScout | 0.675 | 59 | 64.4% | 12.7% | +210 bp/trade |
| DownScout | 0.618 | 69 | 18.8% | 15.8% | -108 bp/trade |

Skill is real only if forward AUC stays above 0.55 and flagged hit rates stay above the base rate over hundreds of scored calls (history: UpScout AUC 0.61, DownScout 0.57 in 2025–26).

## Latest call (2026-12-21T00:15 UTC)

| coin | P(up move 4h) | P(down move 4h) | P(trend turns up) | P(trend turns down) | flags |
|---|---|---|---|---|---|
| TRXUSDT | 23% | 26% | 38% | 0% | DOWN TURN↑ |
| BTCUSDT | 21% | 21% | 35% | 0% |  |
| BNBUSDT | 20% | 21% | 35% | 0% |  |
| ETHUSDT | 20% | 20% | 35% | 0% |  |
| LTCUSDT | 20% | 18% | 34% | 0% |  |
| AVAXUSDT | 20% | 21% | 36% | 0% |  |
| BCHUSDT | 19% | 19% | 34% | 0% |  |
| ADAUSDT | 19% | 22% | 36% | 0% |  |
| APTUSDT | 19% | 19% | 35% | 0% |  |
| UNIUSDT | 19% | 23% | 31% | 0% |  |
| XLMUSDT | 19% | 23% | 38% | 0% | TURN↑ |
| AAVEUSDT | 19% | 21% | 34% | 0% |  |
| DOGEUSDT | 19% | 20% | 32% | 0% |  |
| FILUSDT | 19% | 21% | 34% | 0% |  |
| TIAUSDT | 19% | 19% | 35% | 0% |  |
| WIFUSDT | 18% | 21% | 34% | 0% |  |
| ETCUSDT | 18% | 18% | 33% | 0% |  |
| SUIUSDT | 18% | 19% | 36% | 0% |  |
| LINKUSDT | 18% | 20% | 34% | 0% |  |
| NEARUSDT | 18% | 19% | 34% | 0% |  |
| XRPUSDT | 18% | 18% | 34% | 0% |  |
| SOLUSDT | 18% | 18% | 32% | 0% |  |
| INJUSDT | 17% | 20% | 31% | 0% |  |
| DOTUSDT | 17% | 20% | 32% | 0% |  |
| HBARUSDT | 17% | 18% | 34% | 0% |  |
| OPUSDT | 17% | 21% | 35% | 0% |  |
| SEIUSDT | 17% | 17% | 31% | 0% |  |
| ARBUSDT | 15% | 15% | 29% | 0% |  |
| ATOMUSDT | 14% | 25% | 30% | 0% |  |
