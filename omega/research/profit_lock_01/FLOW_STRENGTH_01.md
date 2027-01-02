# FLOW-STRENGTH-01 — independent volume and relative strength entries

Frozen May/July 2022–26, BTC/ETH/SOL common spot universe, prior month warmup; 60 Binance archive SHA256 matches, all 30 cells valid. 457 candidate setups plus 930 daily controls. Same 1R→fee break-even / 2R→1R / 3R→2R ladder, next-hour entry/24h embargo. No thresholds fit to results. Quote-volume and taker-buy quote-volume from original archive columns. Four causal/control checks passed.

- Volume breakout: close above prior 24h high, hourly quote volume ≥2× prior 48h median, taker buy imbalance ≥0.1.
- Capitulation reclaim: previous negative one-hour return at least twice prior 48h median absolute move, volume ≥2× and imbalance ≤−0.1; current close above previous high and imbalance ≥0.
- Relative leader: strongest 24h return in fixed 3-asset universe, positive own return and median positive, breaks previous six-hour high.
- Relative laggard reclaim: previous weakest 24h return and negative broad median, current close above previous high, volume ≥2× and imbalance ≥0.1.

| Rule | n | All net20 | Held 2025–26 net20 |
| --- | ---: | ---: | ---: |
| Volume breakout | 185 | +0.00629% | −0.04596% |
| Capitulation reclaim | 11 | −0.09823% | −0.41478% |
| Relative leader | 229 | −0.07357% | +0.14244% |
| Relative laggard reclaim | 32 | −0.55701% | −1.10306% |
| Daily control | 930 | −0.09353% | −0.12539% |

Relative leader was +0.5872% in 2025 (44), −0.3024% in 2026 (44); held 99% date-bootstrap [−0.64393,+1.08551], negative 2022–24 and at cost stress. None qualifies. No live trades, no economic promotion. Code and aggregate source checks retained here. Full result SHA eeba4ecd2e45c04bfea8ad0d67ccfaf707d0e6f2c425b6bb2efff3b8fcea86ea; raw archives and individual rows not committed.
