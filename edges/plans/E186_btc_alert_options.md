# E186 Buying Bitcoin options at the big-move alert (direction-free)
Idea (22 Dec 2026): the E173 alert knows when BTC moves big, not which way. A straddle (call + put) pays for size alone.
The question is whether option prices already charge for it.
Alerts: E177/E173 code unchanged, bot-state pinned 247a0956260f3bd42a82921fddf7c7d30a9d9633, validation and final splits as produced by it.
Prices: Deribit public trade history (history.deribit.com), inverse BTC options actually traded.
Entry window: 30 min after the alert candle closes. Expiry: nearest one 6 to 54 h away with at least 2 trades within 2% of the index.
ATM IV = median traded IV of those; straddle at strike = index, Black-Scholes, zero rate. Exit window: 30 min from 4 h later, same
expiry, median IV of trades within 3% of the index (at least 2); the straddle keeps its strike. No usable trades = skipped, counted.
Costs: fee 0.03% of index per leg per side (cap 12.5% of the option price), and 3% of premium lost to the spread per side.
X4 (primary) sell after 4 h. XE hold to expiry (settled at the BTC price then; 0.015% delivery fee, no exit spread).
Return = profit / premium paid. Control: the same trade exactly 7 days earlier when no alert was within 4 h.
Pass (X4): final mean net > 0 with day-clustered t >= 2 on at least 40 days, validation mean net > 0, and final beats the control.
Limits: spread is assumed, not observed. The sealed options-positioning study (to March 2027) is not touched.
