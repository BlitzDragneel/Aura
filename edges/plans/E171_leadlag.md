# E171 Intraday lead-lag: another market's last hour as the direction source
Why: every price-only direction test on the traded market failed (E142-E170). Other markets react first to some news
(index futures to equity flows, the dollar and yields to rates news). Test whether their LAST hour predicts our
markets' NEXT hour.
Data: Yahoo 1h bars, ~730 days to 20 Dec 2026: NQ=F, ES=F, DX-Y.NYB, ^TNX, GC=F, SI=F; BTC from the bots' 15m memory
(OKX, resampled to 1h). Signal at the close of hour t, trade from close t to close t+1 (both markets must have both
bars). "Strong" = |last-hour return| above the 70th percentile of the past 20 days of that leader (past only).
Rules (direction fixed now):
 L1 NQ strong up/down -> BTC same way.  L2 ES -> BTC same way.  L3 DXY strong up -> gold down (down -> up).
 L4 US10Y strong up -> gold down.  L5 BTC strong -> NQ same way.  L6 gold strong -> silver same way.
 L7 DXY strong up -> silver down.  L8 NQ strong -> gold same way (risk-on).
Costs per round trip: BTC 0.14%, gold 0.04%, silver 0.08%, NQ 0.02% (gross also reported).
Periods: first 50% of the common sample discovery, next 25% validation, last 25% final.
Pass: final net > 0 with day-clustered t >= 2, validation > 0, discovery > 0. 8 rules: one may pass by luck; a pass
goes to a forward paper record first.
