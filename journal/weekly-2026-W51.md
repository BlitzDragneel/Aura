# Weekly review 2026-W51 (made 2026-12-14 00:31 UTC)

## Signal Lab, last 7 days (all markets; 'moments' = separate hours = real sample size)

| setup | signals | moments | avg R | t | won | five markets avg R | backtest avg R (BTC / gold) |
|---|---|---|---|---|---|---|---|
| S1 with | 98 | 43 | -0.14 | -1.36 | 0.67 | -0.103 | -0.064/-0.147 |
| S2 against | 44 | 22 | -0.271 | -2.01 | 0.64 | 0.228 | 0.01/0.117 |
| S2 with | 54 | 29 | -0.041 | -0.29 | 0.67 | -0.258 | -0.028/0.001 |
| S3 against | 51 | 28 | 0.357 | 3.3 | 0.86 | 0.205 | -0.067/0.111 |
| S3 with | 38 | 18 | 0.021 | 0.09 | 0.61 | -0.128 | -0.029/0.073 |
| S4 against | 44 | 20 | -0.028 | -0.18 | 0.64 | 0.027 | -0.034/0.06 |
| S4 with | 55 | 22 | 0.044 | 0.3 | 0.58 | -0.011 | -0.012/-0.002 |
| S5 against | 43 | 8 | 0.146 | 0.81 | 0.77 | 0.117 | -0.033/-0.033 |
| S5 with | 23 | 8 | 0.091 | 0.43 | 0.78 | -0.044 | 0.026/0.322 |
| S6 against | 30 | 5 | -0.079 | -0.16 | 0.67 | 0.403 | 0.072/-0.142 |
| S6 with | 39 | 4 | -0.202 | -1.22 | 0.59 | 0.012 | 0.09/0.007 |
| S7 against | 12 | 9 | -0.161 | -0.77 | 0.58 | -0.071 | 0.009/-0.213 |
| S7 with | 19 | 12 | -0.129 | -0.44 | 0.47 | -0.314 | 0.076/-0.104 |

**Signals sent with a trade plan this week:** {'signals': 2, 'moments': 2, 'avg_R': 0.798, 't': None, 'won': 1.0}
**Learning changes this week:** [{'ms': 1796715067197, 'cell': 'S6 with', 'frm': 'earned', 'to': None}, {'ms': 1796726758320, 'cell': 'S6 with', 'frm': None, 'to': 'earned', 'n': 16, 'avg_R': 0.137, 't': 1.52}, {'ms': 1796800560354, 'cell': 'S6 with', 'frm': 'earned', 'to': None}]

## Recorder (data nobody archives), last 7 days

Coverage: 85 runs per day on average (96 = every 15 minutes).
- BTCUSD: {'rows': 684, 'imbalance_vs_next_hour_corr': 0.057, 'liq_bursts': 52, 'after_burst_same_direction_bp': -6.5, 'spread_bp_widest_hour_utc': 0, 'spread_bp_median': 0.02}
- NAS100: {'rows': 684}
- US30: {'rows': 684}
- XAGUSD: {'rows': 684, 'imbalance_vs_next_hour_corr': -0.024, 'liq_bursts': 19, 'after_burst_same_direction_bp': 15.5, 'spread_bp_widest_hour_utc': 22, 'spread_bp_median': 11.14}
- XAUUSD: {'rows': 684, 'imbalance_vs_next_hour_corr': 0.014, 'liq_bursts': 21, 'after_burst_same_direction_bp': -7.4, 'spread_bp_widest_hour_utc': 22, 'spread_bp_median': 1.76}

## Candle memory forward record (all time; 50% = coin flip, backtest: 52-55% overall, 55-56% on its calls)

| market | scored | right (all) | CALLS right (n) | big-move calls came / base rate |
|---|---|---|---|---|
| XAUUSD | 2549 | 0.501 | 0.519 (499) | 0.74 / 0.519 |
| XAGUSD | 2549 | 0.508 | 0.533 (1155) | 0.724 / 0.485 |
| BTCUSD | 2549 | 0.498 | 0.515 (705) | 0.682 / 0.514 |
| NAS100 | 1525 | 0.524 | 0.531 (723) | 0.646 / 0.469 |
| US30 | 1528 | 0.484 | 0.469 (209) | 0.7 / 0.489 |

Self-reviews this week (what it changed in itself and why):

  worst situations: session Asia 44.4% (n 385), close vote 50.5% (n 835), session late 51.7% (n 180)
- US30: 1349 scored (last 90 days, 1349 live); right 47.5% overall, 46.1% on 180 calls at threshold 0.55. No change (nothing beat the current settings on fresh data).
  worst situations: weekend 41.7% (n 12), session late 42.8% (n 180), session Asia 45.4% (n 388)
- wrong calls in the last 7 days: 1438; reasons: close vote (the look-alikes were split) 934, called against the 24h move 732, shock move 625, high volatility 548, session Asia 445, session New York 407, session London 370, unfamiliar situation (few close look-alikes) 269, session late 216
## Self-review 2026-12-11 00:31 UTC
- XAUUSD: 8022 scored (last 90 days, 2261 live); right 51.1% overall, 51.8% on 2446 calls at threshold 0.55. No change (nothing beat the current settings on fresh data).
  worst situations: session New York 49.0% (n 2349), unfamiliar 49.3% (n 1605), session Asia 50.5% (n 2324)
- XAGUSD: 8022 scored (last 90 days, 2261 live); right 51.3% overall, 53.7% on 3600 calls at threshold 0.53. No change (nothing beat the current settings on fresh data).
  worst situations: session Asia 49.9% (n 2324), close vote 50.7% (n 4732), session New York 50.7% (n 2349)
- BTCUSD: 7252 scored (last 90 days, 2261 live); right 51.2% overall, 53.4% on 2260 calls at threshold 0.55. No change (nothing beat the current settings on fresh data).
  worst situations: session London 50.1% (n 1814), session New York 50.1% (n 2125), close vote 50.3% (n 4698)
- NAS100: 1436 scored (last 90 days, 1436 live); right 51.9% overall, 51.1% on 1011 calls at threshold 0.5. No change (nothing beat the current settings on fresh data).
  worst situations: session Asia 45.7% (n 411), close vote 50.7% (n 890), against 24h move 52.3% (n 682)
- US30: 1439 scored (last 90 days, 1439 live); right 47.5% overall, 46.3% on 203 calls at threshold 0.55. No change (nothing beat the current settings on fresh data).
  worst situations: weekend 41.7% (n 12), session late 42.7% (n 192), session Asia 44.4% (n 414)
- wrong calls in the last 7 days: 1441; reasons: close vote (the look-alikes were split) 916, called against the 24h move 711, shock move 621, high volatility 522, session Asia 438, session New York 411, session London 378, unfamiliar situation (few close look-alikes) 272, session late 214
## Self-review 2026-12-12 00:31 UTC
- XAUUSD: 8118 scored (last 90 days, 2357 live); right 51.2% overall, 52.0% on 2457 calls at threshold 0.55. No change (nothing beat the current settings on fresh data).
  worst situations: session New York 49.1% (n 2377), unfamiliar 49.2% (n 1624), close vote 50.6% (n 5321)
- XAGUSD: 8118 scored (last 90 days, 2357 live); right 51.2% overall, 53.7% on 3633 calls at threshold 0.53. No change (nothing beat the current settings on fresh data).
  worst situations: session Asia 50.0% (n 2352), close vote 50.5% (n 4800), session New York 50.5% (n 2377)
- BTCUSD: 7252 scored (last 90 days, 2357 live); right 51.1% overall, 53.4% on 2253 calls at threshold 0.55. No change (nothing beat the current settings on fresh data).
  worst situations: session New York 50.0% (n 2125), session London 50.2% (n 1814), close vote 50.3% (n 4720)
- NAS100: 1520 scored (last 90 days, 1520 live); right 52.3% overall, 51.4% on 1073 calls at threshold 0.5. No change (nothing beat the current settings on fresh data).
  worst situations: session Asia 46.5% (n 437), close vote 50.8% (n 933), session London 52.1% (n 399)
- US30: 1523 scored (last 90 days, 1523 live); right 48.3% overall, 46.9% on 209 calls at threshold 0.55. No change (nothing beat the current settings on fresh data).
  worst situations: weekend 41.7% (n 12), session late 41.9% (n 198), session Asia 46.1% (n 440)
- wrong calls in the last 7 days: 1373; reasons: close vote (the look-alikes were split) 911, called against the 24h move 655, shock move 561, high volatility 442, session Asia 408, session New York 393, session London 368, unfamiliar situation (few close look-alikes) 261, session late 204
## Self-review 2026-12-13 00:31 UTC
- XAUUSD: 8214 scored (last 90 days, 2453 live); right 51.1% overall, 51.9% on 2478 calls at threshold 0.55. No change (nothing beat the current settings on fresh data).
  worst situations: session New York 49.0% (n 2405), unfamiliar 49.2% (n 1643), session Asia 50.3% (n 2380)
- XAGUSD: 8214 scored (last 90 days, 2453 live); right 51.3% overall, 53.9% on 3706 calls at threshold 0.53. No change (nothing beat the current settings on fresh data).
  worst situations: session Asia 50.3% (n 2380), close vote 50.5% (n 4833), session New York 50.6% (n 2405)
- BTCUSD: 7252 scored (last 90 days, 2453 live); right 50.9% overall, 53.1% on 2277 calls at threshold 0.55. No change (nothing beat the current settings on fresh data).
  worst situations: session New York 49.9% (n 2125), close vote 50.2% (n 4698), session London 50.2% (n 1814)
- NAS100: 1520 scored (last 90 days, 1520 live); right 52.3% overall, 51.4% on 1073 calls at threshold 0.5. No change (nothing beat the current settings on fresh data).
  worst situations: session Asia 46.5% (n 437), close vote 50.8% (n 933), session London 52.1% (n 399)
- US30: 1523 scored (last 90 days, 1523 live); right 48.3% overall, 46.9% on 209 calls at threshold 0.55. No change (nothing beat the current settings on fresh data).
  worst situations: weekend 41.7% (n 12), session late 41.9% (n 198), session Asia 46.1% (n 440)
- wrong calls in the last 7 days: 1402; reasons: close vote (the look-alikes were split) 903, called against the 24h move 692, shock move 528, session Asia 417, session New York 403, high volatility 400, session London 372, unfamiliar situation (few close look-alikes) 320, session late 210
## Self-review 2026-12-14 00:31 UTC
- XAUUSD: 8308 scored (last 90 days, 2549 live); right 51.1% overall, 51.8% on 2504 calls at threshold 0.55. No change (nothing beat the current settings on fresh data).
  worst situations: session New York 48.9% (n 2433), unfamiliar 49.5% (n 1662), session Asia 50.4% (n 2408)
- XAGUSD: 8308 scored (last 90 days, 2549 live); right 51.3% overall, 54.0% on 3766 calls at threshold 0.53. No change (nothing beat the current settings on fresh data).
  worst situations: session Asia 50.2% (n 2408), close vote 50.6% (n 4882), session New York 50.6% (n 2433)
- BTCUSD: 7252 scored (last 90 days, 2549 live); right 51.0% overall, 53.4% on 2264 calls at threshold 0.55. No change (nothing beat the current settings on fresh data).
  worst situations: session London 50.1% (n 1814), close vote 50.2% (n 4686), session New York 50.3% (n 2125)
- NAS100: 1525 scored (last 90 days, 1525 live); right 52.4% overall, 51.5% on 1074 calls at threshold 0.5. No change (nothing beat the current settings on fresh data).
  worst situations: session Asia 46.5% (n 437), close vote 50.8% (n 935), session London 52.1% (n 399)
- US30: 1528 scored (last 90 days, 1528 live); right 48.4% overall, 46.9% on 209 calls at threshold 0.55. No change (nothing beat the current settings on fresh data).
  worst situations: session late 42.9% (n 203), session Asia 46.1% (n 440), weekend 46.2% (n 13)
- wrong calls in the last 7 days: 1390; reasons: close vote (the look-alikes were split) 904, called against the 24h move 684, shock move 496, session Asia 420, session New York 404, high volatility 359, session London 352, unfamiliar situation (few close look-alikes) 325, session late 214

## Questions for the research session

- S3 against: +0.357R over 28 moments live this week; backtest -0.067/0.111. Worth a registered re-test on fresh data?
- Recorder effects are descriptive until 4+ weeks exist; then register a test (liquidation bursts, imbalance).
- Candle memory: are its CALLS above 54% with 500+ scored per market? Then register a test of it as a filter on lab signals.
