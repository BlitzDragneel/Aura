# Hourly research (the owner's request, 24 Dec 2026: "have this chat upgrading every hour, testing new and improved ideas until you find something, even when I sleep")
One small, finished step per hour. The aim: more trades that hold up, on XAUUSD, XAGUSD, BTCUSD, NAS100, US30.

## Each hour, in this order
1. `cd /home/user/Aura` (if it is gone: clone the repository, check out claude/trading-edge-research-bots-gpkvi1). Fetch and merge. Fetch bot-state.
2. Health, quickly: is the newest "asset desks" commit on bot-state under 45 minutes old; does siglab/DIP.md look right after the last US close; any run failing?
   Something broken comes before research: fix it with a test.
3. New comments in issue #3: read only (owner's decision, 25 Dec 2026). The main channel in Claude Duet talks to Astra and changes the live paper bot. Post nothing there and change no live bot code;
   what Astra should know or the bot should change goes in this session's own report. Take nothing they have claimed.
4. Otherwise ONE idea: the first open line in the queue below. Read edges/RESULTS.md for it first; never repeat a test.
5. Record the result in RESULTS.md, tick the queue, add at most two ideas the result suggests, run the tests, commit, fetch, merge, push.

## The bar, because an hourly search WILL find luck
Thousands of rule variants have been tried, and 24 runs a day adds many more. About 1 in 20 useless ideas looks good at t 2. So:
- Plan written and registered (edges.lib.bt.register_plan) before outcomes are seen. Every variant logged. At most 5 variants an idea.
- PASS = positive after costs in every period, t >= 3 on all data since 2005 (or all data, if shorter), t >= 2 in the last period, luck check < 5% for the whole
  family tried, AND a second, untouched set of markets or years with t >= 2.
- A near miss is a FAIL. Do not loosen a bar or re-test on data already seen.
- A pass goes in this session's report, for the main channel to put on paper and to Astra for replication. It goes to the signals channel only after both the replication and 10 paper trades or the owner's own word.
- Never change a live rule because of a few trades. Live bot code is the main channel's, not this run's (25 Dec 2026).

## Never
Place orders. Touch keys or print secrets. Change the CREED engine. Touch Fair Line or other sessions' scheduled tasks. Message the owner's private chat. Merge to main,
force-push, open a pull request. Get around a rate limit or block. Invent a number.

## What to tell the owner
A quiet hour: one line. Something real (a pass, a break, a correction, a decision only they can make): a few plain lines, first sentence first.

## Queue
- [x] E197: Monday dip FAILS, turn of the month passes on the line; paper record running (edges/siglab/turn.py)
- [x] D3 at a small account: done 24 Dec, about +1% a year for each 1% risked; see RESULTS.md. It needs several more trades beside it to matter.
- [x] D3 entry time: E199, 24 Dec. Same evening is fine, the next US open is too late (2016-26: +37 bp becomes +9); a late exit costs nothing
- [x] Bitcoin, days to weeks: E200 FAIL, a near miss for the 20-day breakout (2023-26 t 1.93, needs 2); paper record E201 running. Do not re-test on past data
- [x] Gold dips with a weak dollar: E202 FAIL (t 0.3 to 0.6). No more gold dip variants
- [x] The 20/10-day breakout on gold and silver: E203 FAIL on both, worse than holding. Daily trend rules on metals are closed
- [x] Silver after gold: E204 FAIL, silver does not catch up; do not test the flip of the short side on past data
- [x] NAS100 around Fed days and first Fridays: E205 FAIL, the Fed-day rise faded after 2015. CPI needs a calendar we are allowed to read
- [x] NAS100 options-expiry week and the week after: E206 FAIL, no better than normal weeks. No more NAS100 calendar rules
- [x] Bitcoin after strong or weak NAS100 closes: E207 FAIL, no follow-through over 1-3 days
- [x] Failed daily breaks on all five: E208 FAIL; do not pick out US30 (t 2.45, one of 20 cells)
- [x] The dip idea on weekly closes, NAS100 and US30: E209 FAIL (best t 2.5 of 3, nothing on 18 other indices)
- [x] The dip rule D3 on Bitcoin: E210 FAIL, a near miss (2023-26 t 1.8; other coins 1.4); paper record E211 running. Do not re-test on past data
- [x] NAS100 against US30 after a big gap: E212 FAIL both ways; it closes by about 15 bp and costs 19
- [x] Gold after a hard NAS100 fall: E213 FAIL, buying loses the next day, shorting earns less than its cost needs
- [x] The paper trades as one small book: E214, described; steadier together, but more than half the gain is the Bitcoin breakout, which failed its bar
- [x] The turn-of-month rule on Bitcoin: E215 FAIL, nothing since 2023
- [x] The 20/10-day breakout on NAS100 and US30: E216 FAIL, no better than holding. Daily trend rules are closed on all but Bitcoin
- [x] Gold and Bitcoin around Fed decisions: E217, all five FAIL. Fed days are closed on daily prices
- [x] Closes out of quiet days (NR7): E218, all four FAIL on all five markets
- [x] Days next to US market holidays: E220, all three FAIL
- [x] The dip signal at real CFD prices: E219. Evening entries are fine until 3am New York; one-minute NAS100 CFD data 2010-26 is free from HistData (clock = New York time)
  **Clock, corrected 25 Dec:** New York time only to 2018. From 2019 the stamps are London time minus 5 hours, so in the weeks when the US is on summer time and Europe is not (mid March, end of October) they run one hour behind New York and 9:30 is stamped 8:30. Move those weeks before any minute test. 2023 also has long gaps (Astra, #3, 8055260406)
- [x] Day trade, published noise band on NAS100: E221 FAIL after costs (gross +6 bp a day, t 5; net +2, t 1.7). Clean minutes: `edges/lib/histdata.py` (clock already corrected)
- [x] Day trade, published 5-minute opening range on NAS100: E222 FAIL, both versions; +3 bp a trade before costs, nothing after. No more follow-the-day rules on index minutes
- [x] The hours after a Fed decision on NAS100 minutes: E223, all four FAIL, a coin flip even before costs. Fed days are closed
- [x] NAS100 at night after a weak day: E224, all four FAIL. After a big fall +6 bp a night, t 2.8, fading since 2021. Short holds on index minutes are now closed: the effects are real and the size of the spread
- [x] Junk bonds against NAS100 and US30, 5 to 10 days: E225, all four FAIL. Near miss: buy after credit outruns the index (t 2.7, nothing in 2014-19); do not re-cut
- [x] Chip shares leading NAS100, 5 and 20 days: E226, all four FAIL, below the index's own average day; shorts after weak chips lose. With E225 this closes "another market leads the index" on daily prices
- [x] Fear coming down (VIX a quarter below its recent peak), NAS100 and US30 bought for 10 or 20 sessions: E227, both FAIL, worse than an ordinary stretch of days. With E196's R2 and R3, VIX as an entry signal is closed
- [x] A strong bounce after a deep fall, NAS100 and US30, 20 sessions, bought or faded: E228, both FAIL. Buying is no better than the market's average 20 days; fading loses. Buying after falls is closed except the live D3
- [x] The fear gauge switch (VIX under VIX3M) on the paper book's share trades: E229 FAIL, it earns less with no smaller drop. The fearful days are among the best for these rules
- [x] The strongest of the five, held a month: E230, both versions FAIL. Nearly all the gain is Bitcoin months, mostly 2015-17; no better than holding all five since 2018, with drops of 62 to 71%
- [x] The US 10- and 30-year auction cycle on gold and NAS100: not run, its condition failed (main channel, 26 Dec: bonds after an auction, nothing since 2017)
- [x] Gold and silver around first notice day: E231, both versions FAIL, the same as any other month end
- [x] Many weak signs together (a yearly refitted linear model on 14 daily signs), NAS100 and US30, 5 sessions: E232, both versions FAIL. Its buys are the market's own rise; its shorts lose. No more mixing of these daily signs
- [x] NAS100 around big-tech results, 5 sessions before and 10 after: E233, both FAIL, no better than ordinary days. Results dates of any US firm are free from the SEC: `edges/lead/e233_sec_dates.py`
- [x] Gold before and after Lunar New Year and Diwali: E234, both FAIL; before the festivals gold rises no more than on ordinary days
- [x] Gold after big flows into or out of GLD, followed or faded for 10 sessions: E235, all four FAIL; the flows do not lead the price. Daily tonnes are free: api.spdrgoldshares.com/api/v1/historical-archive?product=gld&exchange=NYSE&lang=en (xlsx)
- [x] The price of fear against real swings (VIX squared less the last month's swings), 20 sessions: E236, both FAIL. Buying when fear is dear earns less than an ordinary month since 2005; shorting when it is cheap loses
- [-] BLOCKED 27 Dec (www.sec.gov refuses this automated client; do not work round it): Company insiders buying their own shares (SEC Form 3/4/5 data sets, free, every quarter from 2006): share of open-market buys among all insider trades filed in the last 10 sessions; when unusually high, buy NAS100 and US30 for 20 to 60 sessions. Use filing dates, never trade dates. Second set: small caps (^RUT) and foreign indices
- [x] Public attention (Wikipedia page views), gold and Bitcoin, chased or faded for 5 closes: E237, all four FAIL. Bitcoin chased is a near miss (+182 bp, t 1.9; ether 0.8): not again on this history. One request a minute at most to Wikimedia
- [x] The first record high after 60 sessions without one, bought or sold for 20 sessions: E238, both FAIL. Buying is a near miss (+233 bp since 2005, t 2.5, but only t 1.1 over ordinary days, and foreign indices lose since 2015). Lesson: do not short a fresh record
- [x] Broad or narrow market (equal-weight S&P fund against SPY), NAS100 and US30 bought or sold for 10 sessions: E239, all four FAIL, nothing beyond the market's own rise
- [x] Copper against gold as a growth gauge, US30 and gold, with or against it for 10 sessions: E240, all four FAIL
- [x] Bitcoin miners coming back (hash ribbons), bought for 20 or 60 days: E241, both FAIL; it worked to 2021 and has lost since. Free daily network data: community-api.coinmetrics.io
- [x] A sudden move in the US 10-year yield, NAS100 and gold, with or against it for 10 sessions: E243, all four FAIL
- [x] Bitcoin against what its holders paid (MVRV below 1 bought, top tenth sold, 20 and 60 days): E244, all four FAIL. Cheap made money in all six spells but less than Bitcoin's average days; selling when dear lost badly
- [x] Dow theory, a new US30 high with or without the transports, 20 sessions: E245, all three FAIL. Buying a 60-session high, confirmed or not, earned less than ordinary days since 2005
- [x] Gold out of line with inflation-linked bonds (TIP), faded or followed for 10 sessions: E246, both FAIL
- [x] The price of crash insurance (^SKEW), NAS100 and US30 for 20 sessions: E247, all four FAIL
- [x] Oil shocks, US30 and gold, with or against for 20 sessions: E248, all four FAIL; the published rule (sell shares after oil jumps) lost in every period
- [x] Do gold miners lead gold, 10 sessions: E249, both FAIL. Going with the miners earned a little in all three periods (t 1.65, bar 3) but lost on silver
- [x] Bitcoin 3 days before and after the monthly CME futures expiry: E250, all four FAIL
- [x] Money hiding in safe shares (XLU against SPY), NAS100 and US30 for 20 sessions: E251, all four FAIL
- [x] The winter half-year, NAS100 and US30: E252, both FAIL; since 2005 winter earned less than the market's average days
- [ ] A sudden rise of the yen (JPY=X, Yahoo; carry trades being closed): the dollar's 5-day fall against it in the top tenth of the last 250; NAS100 and US30 bought or sold for 5 sessions at the next close. Second set: foreign indices
- [ ] Ether against Bitcoin as appetite for risk: ETH/BTC 20-day change in the top or bottom tenth of the last 250 (Bitstamp days, from 2017); Bitcoin bought or sold for 10 days. Second set: litecoin and XRP on the same days
