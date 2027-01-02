# OMEGA — FX/METALS-20 paper experiment

Research-only, do not activate in production. Request: 20 entry methods, gold, silver and major FX, tested at 5x/10x/25x. Indicators are generic; the exact combined entry/exit definitions are custom frozen hypotheses, not claims of novel or profitable indicators.

## Rules and timing

EURUSD, GBPUSD, USDJPY, XAUUSD, XAGUSD (HistData indicative cash/CFD-like quotes, not actual Exness fills). June 2025 (May warm-up) and August 2025 (July warm-up). September–October 2025 candidate validation was rejected before scoring each affected instrument because each contained timestamp regressions; October 2026 pilot likewise rejected. August was added as a source-quality replacement without tuning the entry/exit code. No timestamps were repaired or data silently dropped.

All entries long or short from completed UTC 1h bars, 07:00–16:00 UTC weekdays, 24-hour decision embargo, no overnight position (20:00 UTC exit). A 3-second quote delay; executable bid on sell/long exit, ask on buy/short exit. Exact generic quote spread and sensitivity of fixed warm-up-median 1bp additional adverse cost per side. Risk distance = 0.5 × sqrt(24) × 336-hour mean normalized range, frozen at decision. Stop checked on completed five-minute bars; when a full post-entry bar reaches 1R/2R/3R, move stop for the next decision to modeled break-even/1R/2R; uncapped gain. No stop fill at an intrabar high/low. USDJPY P&L converted back to USD with bid/ask. One-third available simulated equity as isolated margin, exact 5x/10x/25x notional; fractional units, no broker lot-size minimum, no extra commission, no overnight swap. Margin exhaustion approximated with quote-path test, not broker stop-out rules. No fills beyond available quote evidence; missed entries/exits counted. Max drawdown uses quote-path marks. Individual accounts are independent, not combined.

## 20 frozen entry hypotheses

1. 24-hour channel break
2. RSI(14) recovery/fade
3. EMA20 reclaim / rejection in EMA50 trend
4. 24-hour channel break plus elevated quote count
5. 6-hour channel break
6. 48-hour channel break
7. Inside-hour range expansion
8. Two-close continuation after channel breakout
9. Prior compressed six-hour range breakout
10. 12-hour liquidity sweep and rejection
11. Failed 24-hour channel breakout and reclaim
12. SMA20/50 crossover
13. EMA8/21 crossover
14. MACD signal cross
15. Bollinger band return inside
16. London fixed-UTC opening range break
17. Prior completed day level sweep
18. Prior-day close-position conditioned follow-through
19. Wide high-activity range rejection
20. Aligned 4/24-hour momentum with pullback confirmation

All use the same paper exit/risks and do not share balances. Quote activity is not centralized real traded volume. Rules 7, 16, 17 and 18 may have limited trades; None or zero trades is evidence of no observed opportunity, not profit.

## Reproduce

In this directory, obtain the original zip archives separately from the [HistData public archive](https://www.histdata.com/download-free-forex-historical-data/). See source manifest inside summary.json. No provider tick data is committed. Within universe20/202506, 202508, 202510, use filenames such as eurusd_202506.zip (lowercase pair). Run python universe20/suite.py 202506, python universe20/quality_replacement.py, python universe20/suite.py 202510. See all_variants.csv for all aggregate outcomes. Four base synthetic risk/timing/currency tests and two suite causality/unique-rule checks pass. No execution-ready or statistical edge conclusion: small sample, highly correlated variants, multiple comparisons, source coverage gaps, no actual fills or true broker commissions. Next step prospective or multi-year independently timestamped replay, not promotion.
