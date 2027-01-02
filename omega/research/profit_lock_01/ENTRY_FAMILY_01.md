# ENTRY-FAMILY-01 — fixed break-even ladder

Frozen June/October 2022–26 BTC/ETH/SOL spot proxy, prior month warmup; no overlap within each symbol/rule for 24h. Same exit as PROFIT-LOCK-02; no retune. 60 provider-checksummed archives, all 30 market-month cells valid. 1,272 candidate setups, 915 daily-open controls; correlated assets/rules not independent. Long-only hourly closes; market next-hour entry. Each rule tested on same available periods with 20bp modeled round-trip and unchanged stop under 100bp stress. Discovery 2022–24; held 2025–26 within this experiment.

- Panic: negative 24h return <= prior 720h quantile 10%.
- Trend pullback: EMA50 > EMA200, price crosses above EMA20.
- Donchian24: close above prior 24h high.
- Compression: prior 6h normalized range <= preceding 168h Q25, close above prior 6h high.
- RSI recovery: Wilder-style EWM RSI14 crosses above 30.
- Daily control: at midnight UTC, not a candidate.

| Rule | n | All net20 | Held net20 |
| --- | ---: | ---: | ---: |
| Panic | 235 | -0.35580% | -0.68468% |
| Trend pullback | 221 | -0.45133% | -0.60824% |
| Donchian24 | 305 | -0.12792% | -0.23115% |
| Compression | 325 | -0.22192% | -0.08330% |
| RSI recovery | 186 | -0.48951% | -0.38702% |
| Daily control | 915 | -0.29621% | -0.37401% |

All five fail all positive-return/stress/lower-bound gates; compression held CI99 [-0.68006,+0.54976], 131 setups over70 days. No promotion, tuning, or post-hoc selection. 4 causal/control synthetic checks pass. This is a historical spot proxy, not OMEGA perpetual execution. Full aggregate includes source manifests and all year metrics; individual rows and raw market prices are not committed. Reproduce with entry_compare.py, break_even_replay.py and replay.py. No production changes.
