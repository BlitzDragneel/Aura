# Fast scouts (15-minute candles, 4-hour horizon) — forward record

Updated 2026-12-22 11:19 UTC. Predictions so far: 3857; scored (horizon passed): 3828. Current models trained to 2026-11-03; historical rows may use earlier models. Every prediction is written before its outcome is known. Information only: no bot trades these.


Prospective paper markouts: prospective_fastup_summary.json (separate hashed model cohorts; no real fills).
| Scout | forward AUC | flagged calls | hit rate when flagged | base rate | paper P&L of flags after costs |
|---|---|---|---|---|---|
| UpScout | 0.663 | 62 | 61.3% | 12.3% | +197 bp/trade |
| DownScout | 0.617 | 87 | 33.3% | 17.1% | -55 bp/trade |

Skill is real only if forward AUC stays above 0.55 and flagged hit rates stay above the base rate over hundreds of scored calls (history: UpScout AUC 0.61, DownScout 0.57 in 2025–26).

## Latest call (2026-12-22T11:00 UTC)

| coin | P(up move 4h) | P(down move 4h) | P(trend turns up) | P(trend turns down) | flags |
|---|---|---|---|---|---|
| ARBUSDT | 20% | 19% | 0% | 35% |  |
| UNIUSDT | 18% | 21% | 0% | 38% | TURN↓ |
| XLMUSDT | 18% | 21% | 0% | 37% |  |
| DOTUSDT | 18% | 20% | 31% | 0% |  |
| LTCUSDT | 18% | 23% | 0% | 36% |  |
| ETCUSDT | 17% | 24% | 0% | 39% | TURN↓ |
| SEIUSDT | 17% | 22% | 0% | 37% |  |
| WIFUSDT | 17% | 20% | 0% | 34% |  |
| TRXUSDT | 17% | 23% | 0% | 35% |  |
| AAVEUSDT | 16% | 21% | 0% | 38% |  |
| APTUSDT | 16% | 21% | 0% | 36% |  |
| TIAUSDT | 16% | 21% | 0% | 35% |  |
| NEARUSDT | 16% | 20% | 0% | 36% |  |
| BNBUSDT | 16% | 20% | 0% | 36% |  |
| AVAXUSDT | 16% | 21% | 0% | 36% |  |
| BCHUSDT | 16% | 20% | 0% | 37% |  |
| LINKUSDT | 16% | 21% | 0% | 38% |  |
| INJUSDT | 16% | 22% | 0% | 38% | TURN↓ |
| SOLUSDT | 16% | 21% | 0% | 35% |  |
| SUIUSDT | 16% | 21% | 0% | 36% |  |
| ATOMUSDT | 16% | 19% | 0% | 34% |  |
| OPUSDT | 16% | 20% | 0% | 35% |  |
| HBARUSDT | 15% | 20% | 0% | 34% |  |
| ADAUSDT | 15% | 21% | 0% | 36% |  |
| XRPUSDT | 15% | 21% | 0% | 37% |  |
| BTCUSDT | 15% | 20% | 0% | 36% |  |
| DOGEUSDT | 15% | 22% | 0% | 36% |  |
| FILUSDT | 15% | 19% | 0% | 41% | TURN↓ |
| ETHUSDT | 14% | 21% | 0% | 38% | TURN↓ |
