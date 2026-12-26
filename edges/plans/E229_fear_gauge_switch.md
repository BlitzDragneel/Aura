# E229 Fear gauge switch on the paper book's share trades (26 Dec 2026)
Share trades of the paper book as sized in E214 (1% risk): the NAS100 dip D3 with its 3-ATR stop, and turn of the month (half NAS100, half US30). ^VIX and ^VIX3M daily closes, 17 Jul 2006 to 23 Dec 2026 (Yahoo).
Switch: in the market only on evenings when ^VIX closes under ^VIX3M. Otherwise out at that close; back in at a later close if the switch is on again and the rule still holds. Every entry pays its cost again.
One version. A switch is not a trade, so the bar is adapted, and set here before any result:
PASS = return per unit of risk (mean / deviation of daily account returns) higher with the switch than without in each of 2006-12 / 2013-18 / 2019-26; money made over all years not lower;
better than 95% of 1000 random time shifts of the switch, on return per unit of risk; and a second set: the same two rules on 16 foreign indices (switch from the US evening before), also higher and better than 95% of its shifts.
For information: worst drop with and without, share of position days removed, each rule alone, and the average result of the removed days. Not repeated with other levels or gauges if it fails.
