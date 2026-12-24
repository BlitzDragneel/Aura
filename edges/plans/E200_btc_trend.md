# E200 Bitcoin trend trades, days to weeks (24 Dec 2026)
Daily closes (00:00 UTC), Yahoo, Sep 2014 on. Published settings, no tuning. Position decided at a close, earned from the next day.
 T1 20-day breakout: long on a new 20-day high close, out on a new 10-day low close   T2 same, 55 in / 20 out   T3 same, 100 in / 50 out
 T4 28-day momentum: each Monday's close, long if the price is above its close 28 days before, else flat          T5 = T1 plus the mirror short
Costs: 0.07% per side; longs pay 11% a year (the exchanges' base funding rate 0.01% per 8 h), shorts receive nothing. Sensitivity: 25% a year (broker-like).
Periods: to 2018 / 2019-22 / 2023-26. Tests on daily net returns, Newey-West t (10 lags). "Timing" = alpha of the rule against simply holding the coin with the
same costs, because Bitcoin rose hugely and any long rule looks good.
PASS (edges/HOURLY.md): net > 0 in all three periods; t >= 3 on all data; t >= 2 in 2023-26; timing alpha t >= 2; luck: random circular shifts of the positions,
share of draws where ANY of the five meets the first three conditions < 5%; and second set: equal-weight mean of the other coins, net t >= 2 and alpha t >= 2.
Second set fixed now, partly faded coins on purpose: ETH LTC XRP XLM XMR DASH ETC ZEC NEO BCH DOGE. Dead coins are still missing, which flatters it.
Known before: E51 (4h breakouts, 10 coins) and E92 (1-5 day momentum) failed; 2020-26 Bitcoin has been looked at many times, so only a strong result counts.
Amendment 1 (24 Dec, before any outcome was seen): Yahoo limits this machine (429), so Bitcoin comes from Bitstamp's public daily candles (from 17 Sep 2014) and the
second set from Binance's public archive of daily spot candles against USDT (from its first month, 2017 or later; XMR ends when it was delisted). All else unchanged.
