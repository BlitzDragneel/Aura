# E254 Oil and gas, the day after a big surprise in the weekly US stock report (28 Dec 2026)
Cause: the crude (usually Wed 10:30 New York) and natural gas (usually Thu 10:30) stock reports have fixed dates and a published forecast. If a big surprise is digested slowly the next day follows it; if it is overdone the next day gives it back.
Reports: actual and forecast from the Forex Factory calendar set by Ehsanrs2 (Hugging Face, MIT, a third-party scrape), 4 Jan 2007 to 3 Apr 2025; it ends there, so nothing after that is judged. EIA's own site refuses downloads from here.
Surprise = actual less forecast. Big = its size is above the 67th percentile of the sizes of the 52 reports before it. Less in store than forecast = bullish.
 FOLLOW: bullish buy, bearish short.  FADE: the opposite.
Market: the funds USO (oil) and UNG (gas), Yahoo, split-adjusted: they hold futures and roll them, so no false jump on roll days. In at the New York close of the report day, out at the next close. Both pooled, one book.
Costs, assumed for a CFD account (not measured): oil 6 bp, gas 25 bp a round trip; longs pay 6.5% a year, shorts get nothing. t by week.
Periods: choosing to 31 Dec 2019, judged 2020 to Apr 2025. About 17 trades a year on each market.
PASS (edges/HUNTER.md): net > 0 with t >= 2 in both periods; t >= 3 over all; above 95% of 2000 draws of random days (same market, period and side counts, same costs); oil and gas each > 0 over all.
Also shown, and needed before any pass is called one: in at the next open instead; the front futures CL=F and NG=F with trades within one session of a roll left out (second price source); BNO and UGA on the crude report.
Check that the data means what it says, not a trade: the report day's own move, close to close, should go with the surprise.
Not repeated with other cut-offs or holds if it fails.
