# Weekly review 2026-W50 (made 2026-12-07 00:31 UTC)

## Signal Lab, last 7 days (all markets; 'moments' = separate hours = real sample size)

| setup | signals | moments | avg R | t | won | five markets avg R | backtest avg R (BTC / gold) |
|---|---|---|---|---|---|---|---|
| S1 with | 96 | 39 | -0.047 | -0.39 | 0.67 | -0.01 | -0.064/-0.147 |
| S2 against | 41 | 28 | -0.22 | -1.59 | 0.61 | -0.242 | 0.01/0.117 |
| S2 with | 56 | 25 | 0.111 | 0.81 | 0.77 | 0.231 | -0.028/0.001 |
| S3 against | 58 | 27 | -0.054 | -0.42 | 0.74 | -0.391 | -0.067/0.111 |
| S3 with | 35 | 18 | -0.248 | -1.64 | 0.51 | -0.374 | -0.029/0.073 |
| S4 against | 41 | 18 | -0.112 | -0.8 | 0.78 | -0.208 | -0.034/0.06 |
| S4 with | 55 | 19 | 0.122 | 0.89 | 0.67 | -0.097 | -0.012/-0.002 |
| S5 against | 23 | 9 | -0.067 | -0.26 | 0.78 | 0.067 | -0.033/-0.033 |
| S5 with | 35 | 8 | -0.165 | -0.63 | 0.54 | -0.088 | 0.026/0.322 |
| S6 against | 10 | 4 | 0.604 | 3.25 | 1.0 | 0.461 | 0.072/-0.142 |
| S6 with | 61 | 5 | 0.276 | 4.18 | 0.89 | 0.008 | 0.09/0.007 |
| S7 against | 11 | 5 | -0.279 | -0.87 | 0.18 | -0.274 | 0.009/-0.213 |
| S7 with | 36 | 16 | -0.026 | -0.13 | 0.83 | -0.108 | 0.076/-0.104 |
**Learning changes this week:** [{'ms': 1796174156743, 'cell': 'S4 with', 'frm': 'muted', 'to': None}, {'ms': 1796199366088, 'cell': 'S4 with', 'frm': None, 'to': 'muted', 'n': 48, 'avg_R': -0.154, 't': -1.52}, {'ms': 1796202067143, 'cell': 'S4 with', 'frm': 'muted', 'to': None}, {'ms': 1796220960444, 'cell': 'S5 with', 'frm': None, 'to': 'muted', 'n': 20, 'avg_R': -0.209, 't': -1.65}, {'ms': 1796225459518, 'cell': 'S5 against', 'frm': None, 'to': 'muted', 'n': 17, 'avg_R': -0.286, 't': -1.59}, {'ms': 1796263270365, 'cell': 'S4 with', 'frm': None, 'to': 'muted', 'n': 51, 'avg_R': -0.173, 't': -1.73}, {'ms': 1796275877082, 'cell': 'S4 with', 'frm': 'muted', 'to': None}, {'ms': 1796291153868, 'cell': 'S5 against', 'frm': 'muted', 'to': None}, {'ms': 1796350557897, 'cell': 'S4 with', 'frm': None, 'to': 'muted', 'n': 54, 'avg_R': -0.152, 't': -1.6}, {'ms': 1796351461916, 'cell': 'S4 with', 'frm': 'muted', 'to': None}, {'ms': 1796369455884, 'cell': 'S6 with', 'frm': None, 'to': 'earned', 'n': 15, 'avg_R': 0.144, 't': 1.59}, {'ms': 1796378465623, 'cell': 'S5 with', 'frm': 'muted', 'to': None}, {'ms': 1796383859924, 'cell': 'S5 with', 'frm': None, 'to': 'muted', 'n': 22, 'avg_R': -0.195, 't': -1.68}, {'ms': 1796395559558, 'cell': 'S5 with', 'frm': 'muted', 'to': None}]

## Recorder (data nobody archives), last 7 days

Coverage: 86 runs per day on average (96 = every 15 minutes).
- BTCUSD: {'rows': 688, 'imbalance_vs_next_hour_corr': 0.004, 'liq_bursts': 60, 'after_burst_same_direction_bp': 26.3, 'spread_bp_widest_hour_utc': 0, 'spread_bp_median': 0.02}
- NAS100: {'rows': 688}
- US30: {'rows': 688}
- XAGUSD: {'rows': 688, 'imbalance_vs_next_hour_corr': -0.009, 'liq_bursts': 24, 'after_burst_same_direction_bp': -2.7, 'spread_bp_widest_hour_utc': 22, 'spread_bp_median': 9.72}
- XAUUSD: {'rows': 688, 'imbalance_vs_next_hour_corr': -0.043, 'liq_bursts': 28, 'after_burst_same_direction_bp': -11.6, 'spread_bp_widest_hour_utc': 6, 'spread_bp_median': 1.8}

## Candle memory forward record (all time; 50% = coin flip, backtest: 52-55% overall, 55-56% on its calls)

| market | scored | right (all) | CALLS right (n) | big-move calls came / base rate |
|---|---|---|---|---|
| XAUUSD | 1878 | 0.491 | 0.499 (383) | 0.0 / 0.0 |
| XAGUSD | 1878 | 0.515 | 0.532 (861) | 0.0 / 0.0 |
| BTCUSD | 1878 | 0.496 | 0.515 (501) | 0.0 / 0.0 |
| NAS100 | 1077 | 0.505 | 0.523 (482) | 0.0 / 0.0 |
| US30 | 1079 | 0.471 | 0.45 (151) | 0.0 / 0.0 |

Self-reviews this week (what it changed in itself and why):

  worst situations: session Asia 45.1% (n 255), against 24h move 49.7% (n 463), close vote 50.8% (n 553)
- US30: 899 scored (last 90 days, 899 live); right 46.9% overall, 47.0% on 115 calls at threshold 0.55. No change (nothing beat the current settings on fresh data).
  worst situations: against 24h move 43.4% (n 366), session London 45.5% (n 231), session late 46.7% (n 120)
- wrong calls in the last 7 days: 1332; reasons: close vote (the look-alikes were split) 853, called against the 24h move 704, session New York 418, shock move 390, session Asia 366, session London 353, high volatility 347, unfamiliar situation (few close look-alikes) 281, session late 195
## Self-review 2026-12-04 00:31 UTC
- XAUUSD: 7351 scored (last 90 days, 1590 live); right 51.1% overall, 51.6% on 2241 calls at threshold 0.55. No change (nothing beat the current settings on fresh data).
  worst situations: session New York 49.3% (n 2154), unfamiliar 49.5% (n 1471), close vote 50.5% (n 4763)
- XAGUSD: 7351 scored (last 90 days, 1590 live); right 51.6% overall, 54.1% on 3323 calls at threshold 0.53. No change (nothing beat the current settings on fresh data).
  worst situations: session Asia 50.0% (n 2128), session New York 50.8% (n 2154), close vote 50.9% (n 4317)
- BTCUSD: 7253 scored (last 90 days, 1590 live); right 51.4% overall, 53.7% on 2253 calls at threshold 0.55. No change (nothing beat the current settings on fresh data).
  worst situations: close vote 50.2% (n 4705), session New York 50.4% (n 2126), session London 50.7% (n 1814)
- NAS100: 987 scored (last 90 days, 987 live); right 51.4% overall, 51.0% on 692 calls at threshold 0.5. No change (nothing beat the current settings on fresh data).
  worst situations: session Asia 44.5% (n 281), close vote 50.7% (n 615), against 24h move 51.1% (n 511)
- US30: 989 scored (last 90 days, 989 live); right 47.5% overall, 45.5% on 132 calls at threshold 0.55. No change (nothing beat the current settings on fresh data).
  worst situations: session late 43.9% (n 132), against 24h move 45.3% (n 415), session London 47.1% (n 255)
- wrong calls in the last 7 days: 1431; reasons: close vote (the look-alikes were split) 921, called against the 24h move 744, shock move 476, session New York 436, high volatility 428, session Asia 395, session London 385, unfamiliar situation (few close look-alikes) 316, session late 215
## Self-review 2026-12-05 00:31 UTC
- XAUUSD: 7447 scored (last 90 days, 1686 live); right 50.9% overall, 51.2% on 2289 calls at threshold 0.55. No change (nothing beat the current settings on fresh data).
  worst situations: session New York 49.0% (n 2182), unfamiliar 49.3% (n 1490), session Asia 50.1% (n 2156)
- XAGUSD: 7447 scored (last 90 days, 1686 live); right 51.5% overall, 54.0% on 3382 calls at threshold 0.53. No change (nothing beat the current settings on fresh data).
  worst situations: session Asia 50.1% (n 2156), session New York 50.8% (n 2182), close vote 50.9% (n 4367)
- BTCUSD: 7253 scored (last 90 days, 1686 live); right 51.1% overall, 53.4% on 2236 calls at threshold 0.55. No change (nothing beat the current settings on fresh data).
  worst situations: session New York 50.0% (n 2126), close vote 50.1% (n 4717), session London 50.4% (n 1814)
- NAS100: 1071 scored (last 90 days, 1071 live); right 50.4% overall, 50.0% on 760 calls at threshold 0.5. No change (nothing beat the current settings on fresh data).
  worst situations: session Asia 43.0% (n 307), close vote 49.6% (n 670), against 24h move 50.5% (n 556)
- US30: 1073 scored (last 90 days, 1073 live); right 47.2% overall, 45.6% on 149 calls at threshold 0.55. No change (nothing beat the current settings on fresh data).
  worst situations: session late 44.9% (n 138), against 24h move 45.6% (n 441), unfamiliar 46.0% (n 215)
- wrong calls in the last 7 days: 1546; reasons: close vote (the look-alikes were split) 962, called against the 24h move 781, shock move 572, high volatility 491, session New York 458, session Asia 446, session London 411, unfamiliar situation (few close look-alikes) 319, session late 231
## Self-review 2026-12-06 00:31 UTC
- XAUUSD: 7543 scored (last 90 days, 1782 live); right 51.0% overall, 51.5% on 2334 calls at threshold 0.55. No change (nothing beat the current settings on fresh data).
  worst situations: session New York 49.2% (n 2210), unfamiliar 49.7% (n 1509), session Asia 50.0% (n 2184)
- XAGUSD: 7543 scored (last 90 days, 1782 live); right 51.6% overall, 54.1% on 3426 calls at threshold 0.53. No change (nothing beat the current settings on fresh data).
  worst situations: session Asia 50.1% (n 2184), close vote 50.9% (n 4428), session New York 51.0% (n 2210)
- BTCUSD: 7253 scored (last 90 days, 1782 live); right 51.0% overall, 53.3% on 2231 calls at threshold 0.55. No change (nothing beat the current settings on fresh data).
  worst situations: session New York 50.0% (n 2126), close vote 50.1% (n 4702), session London 50.1% (n 1814)
- NAS100: 1071 scored (last 90 days, 1071 live); right 50.4% overall, 50.0% on 760 calls at threshold 0.5. No change (nothing beat the current settings on fresh data).
  worst situations: session Asia 43.0% (n 307), close vote 49.6% (n 670), against 24h move 50.5% (n 556)
- US30: 1073 scored (last 90 days, 1073 live); right 47.2% overall, 45.6% on 149 calls at threshold 0.55. No change (nothing beat the current settings on fresh data).
  worst situations: session late 44.9% (n 138), against 24h move 45.6% (n 441), unfamiliar 46.0% (n 215)
- wrong calls in the last 7 days: 1539; reasons: close vote (the look-alikes were split) 984, called against the 24h move 780, shock move 611, high volatility 541, session Asia 451, session New York 450, session London 410, unfamiliar situation (few close look-alikes) 306, session late 228
## Self-review 2026-12-07 00:31 UTC
- XAUUSD: 7639 scored (last 90 days, 1878 live); right 50.9% overall, 51.5% on 2347 calls at threshold 0.55. No change (nothing beat the current settings on fresh data).
  worst situations: session New York 49.3% (n 2238), unfamiliar 49.6% (n 1528), session Asia 50.0% (n 2212)
- XAGUSD: 7639 scored (last 90 days, 1878 live); right 51.5% overall, 54.0% on 3474 calls at threshold 0.53. No change (nothing beat the current settings on fresh data).
  worst situations: session Asia 50.1% (n 2212), session New York 50.8% (n 2238), close vote 50.9% (n 4469)
- BTCUSD: 7253 scored (last 90 days, 1878 live); right 51.0% overall, 53.5% on 2248 calls at threshold 0.55. No change (nothing beat the current settings on fresh data).
  worst situations: session London 49.7% (n 1814), close vote 50.1% (n 4697), session New York 50.2% (n 2126)
- NAS100: 1077 scored (last 90 days, 1077 live); right 50.5% overall, 50.1% on 763 calls at threshold 0.5. No change (nothing beat the current settings on fresh data).
  worst situations: session Asia 43.0% (n 307), close vote 49.6% (n 675), against 24h move 50.9% (n 560)
- US30: 1079 scored (last 90 days, 1079 live); right 47.1% overall, 45.0% on 151 calls at threshold 0.55. No change (nothing beat the current settings on fresh data).
  worst situations: session late 44.4% (n 144), against 24h move 45.8% (n 443), unfamiliar 46.3% (n 216)
- wrong calls in the last 7 days: 1532; reasons: close vote (the look-alikes were split) 988, called against the 24h move 789, shock move 626, high volatility 563, session Asia 447, session New York 440, session London 423, unfamiliar situation (few close look-alikes) 307, session late 222

## Questions for the research session

- S2 with: +0.111R over 25 moments live this week; backtest -0.028/0.001. Worth a registered re-test on fresh data?
- S4 with: +0.122R over 19 moments live this week; backtest -0.012/-0.002. Worth a registered re-test on fresh data?
- Recorder effects are descriptive until 4+ weeks exist; then register a test (liquidation bursts, imbalance).
- Candle memory: are its CALLS above 54% with 500+ scored per market? Then register a test of it as a filter on lab signals.
