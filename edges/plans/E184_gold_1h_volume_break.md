# E184 Gold 1h volume breakout on unseen, older data
E183 cell "A2 1h XAUUSD" (+0.209R, 212 trades, t 2.46, Dec 2025-Nov 2026) was picked after looking at five markets and eight rule cells,
so it is a lead, not a result. One confirmation: identical rule and code (A2, 1h, 0.20 spread) on COMEX gold futures GC=F hourly
bars from Yahoo, only bars BEFORE 2025-12-11 (no overlap with the E183 gold sample).
Pass: mean R > 0 with t >= 2 and both halves positive. Silver (SI=F, 0.03) reported for information. No variants.
Amendment before any result: Yahoo refused (HTTP 429, rate limit), so no data was seen. Source is now axb0306/cme-futures-ohlc
@60abd3fb GC and SI 1h, 2025-03-21 up to 2025-12-10. Everything else unchanged.
Second amendment: the GC archive proved corrupt (illiquid contracts mixed in: volume 1-6 bars 140 USD off; monthly median volume 5-17
from Aug to Nov 2025). That run (-0.125R, 116 trades) is VOID, and so is its silver run. Yahoo answered again, so the original source (GC=F) is used
as first planned, saved to edges/data/yahoo_1h_GC.csv. Rule, dates and pass bar unchanged. Silver dropped.
