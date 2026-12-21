# E177 Direction at BTC big-move alert moments: follow the trend going into the alert?
Alert set: exactly the E173 BTC alerts (same model, locked 95th-percentile cut, gap-free rows, purge, 1 per 4h),
validation and final periods as E173. Only BTCUSD (the one market whose alert passed E173).
Direction at the alert bar t (closed bars only):
- D1: sign(close[t] - close[t-4])  (last 1h)
- D4: sign(close[t] - close[t-16]) (last 4h)
Trade: enter at close t, exit at close t+16 (the 4h alert window), no stop/target. Net bp after the owner's spread
(USD 10 round trip / entry price). The variant with the higher validation mean is chosen; only it is judged on final.
Pass: chosen variant in final: >= 30 alert days, mean net bp > 0, day-clustered t >= 2, and > its fade (opposite
sign) mean. Gross hit rate and the mean of the always-long side reported as context (BTC drift).
