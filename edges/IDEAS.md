# Edge Hunter backlog (top = next). Tick with the verdict when done; add new ideas below.
Working branch: claude/trading-edge-research-bots-gpkvi1
The hourly job in the owner's main chat has its own queue in edges/HOURLY.md; do not take ideas from there.
Owner's priority (15 Nov): DIRECTION signals on gold, silver, BTC (+ NAS100, US30, the lab's coins) that beat
Profit4Life; alerts when moves happen. Done since 13 Nov: E140–E153 (all FAIL except timing: WATCH and news size).
Before every test: read edges/RESULTS.md from E140 on. The live Signal Lab (edges/siglab) and its forward record
(bot-state/siglab/signals.json) outrank backtests: grade setups from it weekly.

## Done
- [x] Volatility-managed holding — E84 FAIL (benefit = holding less, not timing)
- [x] US index overnight drift — E83 FAIL after CFD costs (real gross +5 bp/night; ETF at a zero-commission broker +7.7%/yr, t 1.45)

## Daily-goal queue (from 24 Dec 2026, take these first, one a day; goal and bar at the top of HUNTER.md)
- [x] Weak close on 12 country funds (t 2.5, near miss), 5 commodity funds, 29 coins, 7 currency pairs; slow trend on 32 markets; strong-close shorts below the 200-day average; bonds and gold after
      a 2% share fall: all FAIL. Month-end bond buying: PASS, on paper (`edges/bots/month_end_bonds.py`). 24 Dec.
- [x] **Weak close on foreign indices at their OWN close** (done 25 Dec on five indices 2005-20: FAIL; the funds fall at the next open too) (Yahoo ^GDAXI ^FTSE ^FCHI ^N225 ^HSI ^AXJO ^KS11, from 1990 where served): the New York funds were a near miss, one frozen rule, fresh prices.
- [x] **Month-end bonds abroad** (German and UK 10-year done 25 Dec: right direction, t 1.7 and 1.9) (two funds outside the US done 24 Dec, right direction, judged t 1.5: only prices of the German, UK or Japanese bonds themselves add anything): the same buying by funds in German, UK and Japanese government bond futures or funds. A second market for the only non-share rule that passed.
- [x] (26 Dec: FAIL, +25 bp to 2016, -14 since 2017) **Treasury auction cycle**: US 10- and 30-year bonds sag into an auction and recover after it (published). Auction dates from treasurydirect.gov. Buy the auction-day close, hold 5 days.
- [x] (not run: the auction rule failed) **Gold around the US 10-year auction and Fed days**: only if the auction rule passes.
- [x] (28 Dec: plan locked as E253, one score at 20 entry days or 31 Dec 2027, don't look before) **Bitcoin after its own 5% day**: +4.47% a trade for UpScout after such days, but only 25 weeks and seen afterwards. Lock the plan now, judge on days after 24 Dec 2026 only.
- [x] (E254, 28 Dec: FAIL both ways; the news is in the price by the close) **Oil and gas around weekly stock reports** (Wednesday and Thursday 15:30 UTC; dates are fixed): the day after a big surprise, follow or fade, one version each. A commodity rule with a cause.
- [x] (E229, 26 Dec: FAIL on the share trades, less money and no smaller drop) **Fear gauge switch for the whole book**: hold the share rules only while ^VIX is under ^VIX3M. One version, judged on the book, not on single rules.
- [x] **Euro and pound around the ECB, London and Tokyo fixes** (25 Dec, RESULTS.md last section): real to 2019, gone since. FAIL, no other clock times. **The everyday book** of six rules: near miss, closed as it is. Wanted next: a rule on gold, EURUSD or GBPUSD with a cause, above zero since 2020.
- [x] (26 Dec: FAIL, t 5 to 2018, nothing since 2019) **Dollar/yen gotobi**: hourly prices only (never Twelve Data daily). Tokyo 9:55 dollar/yen on days ending in 5 or 0 (published "gotobi").
- [x] (E255, 29 Dec: FAIL, -25 bp a trade, t -2.5; the move is over in 5 minutes and half of it comes back) **Oil in the hour after a big stock-report surprise** (from E254): all of the move comes on the report day. One version on minute prices: in 5 minutes after 10:30 New York, out at the 14:30 settlement. Needs oil minutes (HistData, mind its clock) and a real spread at that minute.
- [ ] **Recorder, Bitcoin liquidation bursts** (weekly question, W53): follow the burst for an hour, one version, plan before opening the files, t by day.
- [ ] **Oil against a big stock-report surprise, new reports only** (from E255, seen after the fact, +6 bp net, t 0.6): only if a forecast feed for reports after Apr 2025 turns up. Lock one version before opening it (sell the surprise at +5 minutes, out at 14:30); needs about 250 reports or a much bigger effect, so low priority.
- [ ] **Candle memory's silver calls as a filter on silver lab signals** (54.1% of 1,792 calls): only calls after 28 Dec 2026, one score at 100 signals.

- [x] Done 26 Dec, don't repeat (RESULTS.md, "Forced traders and known clocks"): gotobi before and after the fix, month-end currency hedging, even weeks after the Fed, mid-month pay days, bond auctions, bitcoin funds at 4 PM,
      new coins sold against bitcoin, bitcoin's crowded-short rule on eight other futures markets and on ether. All FAIL. Month-end bonds on LQD, MBB, TIP, MUB: PASS, on paper as a second book.
      What it says about where to look: every known clock that is cheap to trade died between 2016 and 2019. Look for flows that are slow, costly or awkward to trade against.
- [x] Done 28 Dec, don't repeat (RESULTS.md, "Slow and awkward flows"): trend in managed currencies, high-interest currencies, Korea's Bitcoin price gap, the yuan alone. All FAIL.
- [x] Done 28 Dec, don't repeat (RESULTS.md, "Offering the price on a prediction market, and token releases"): resting offers, answers that must add to one, near-certain answers, coins about to release locked tokens. All FAIL. Token releases could be asked again only with dated records and the coins that died.
- [x] Done 29 Dec, don't repeat: one share before a reverse split that rounds up (RESULTS.md). Real, tiny, needs the right broker.
- [ ] **Next: real buy and sell orders AT marked levels, Bitcoin** (absorption, trapped traders after a failed break, stacked imbalance, the busiest price). Without levels it failed (E170, E189, E190). Plan is locked outside this repo; it waits for access to 13 months of trades with taker side (Hydromancer Reservoir, CC BY 4.0). Don't start a second version of it.
- [x] Done 27 Dec, don't repeat (RESULTS.md, "Textbook technical analysis"): 52 textbook chart, candle, level and indicator rules on the owner's six markets at 1 hour, 4 hours and days, Fibonacci included. Closed at 1 hour, no new settings.
      One pass on days (stochastic back over 20 above the 200-day average), but the trend did it: forward test only, one score on 7 Jan 2030. Look up an idea's old name before testing it. Never fade the first touch of a round number.
      Not scored, still open if volume with usable terms turns up: VWAP, OBV, volume profile. Also not scored: channels, Keltner, cup and handle.
- [x] Done 26 Dec, don't repeat (RESULTS.md, "Too late in, too long in"): entries only in the middle of a move, profit in parts at TP1 to TP3, out on a stall, out after giving back half. All FAIL on chart rules, trend riding, weak close and crash buys.
      One to record on new days only: crash buys sold in thirds at TP1 to TP3 (+0.2% a buy, t 1.1).
- [x] Done 24 Dec, don't repeat (RESULTS.md, last two sections): funding income on BTC and ETH, 60/40 rebalancing, oil and gas near against far, VIX near against far, crash bounce on the hardest hit coins,
      trend with adding, explosion day after a 15% jump.
- [x] Done 24 Dec, don't repeat (RESULTS.md, last section): planned entries on bold rules, comeback coins, shorting broken runs, first dip, trend riding with a market switch or hedged with BTC and ETH.
- [x] Done 24 Dec, don't repeat (RESULTS.md, "150 to 500 pips a day"): nine published gold day-trading rules word for word (first-hour, initial balance, 8:45 New York, London range on two clocks, night range,
      London range with the daily trend). All FAIL; costs are not the reason. One lead only, no tuning: the London range on the broker clock, to be read on days after 24 Dec 2026.
- [x] Done 24 Dec, don't repeat (RESULTS.md, "Chart Rules"): double top with neckline retest, trend change retest, wick to support, pullback in a downtrend, strong close retest, spike base, climax base,
      bull flag retest, and the "beginner" side of each, on gold (4 time frames) and 8 other markets. All setups FAIL. Riding a 3-ATR candle on 4 hours is closed for past prices; forward days only.
- [x] Done 24 Dec, don't repeat (RESULTS.md, "Taught chart ideas"): swing points, equal highs and lows, sweeps, change of character, order blocks, fair value gaps (first return, midpoint, rejection, inverse,
      breakaway), day-hour-5-minute, yesterday's box, hanging man, the 10:00 and 10:15 opens, each with and without its conditions. Nothing usable alone. Confirmation entries don't improve our own rules.
- [x] Done 25 Dec, don't repeat (RESULTS.md, last two sections): every kind of chart idea on the owner's six markets (gold, BTC, EURUSD, GBPUSD, US500, US30), losers and winners taken apart, and three strategies of our own.
      Judge new ideas on those six; altcoins are extra data. No more entry patterns on 5m and 15m. Weak close at the market's own close is done for UK, France, the Netherlands, Japan and Australia (all fail), and
      month-end buying of German and UK 10-year bonds is right in direction, t 1.7 and 1.9 (2005-20).
- [x] **Joining a running move on 4h**: not confirmed, 25 Dec (RESULTS.md, "Corrections after the audit"). BTC 2012-17, never used, made -0.06 R; without BTC nothing is left since 2020. Don't tune it.
- For every new test: above zero before AND after 2020, buys at a price that could be had, and say the smallest edge the number of trades could show.
- [ ] **Crash bounce with the dead coins in it**: the 24 Dec pass is thin and used only coins that still trade. Same frozen rule on a list as it stood at the time (LUNA, FTT and the rest). One run, no tuning.
- Every rule that buys at a close: score it at the next open as well, before calling it a pass.

## Next (queue from 15 Nov, top first)
- [x] **E189-R2: Astra's audit of E189 on minute data** — run 23 Dec: part C FAIL, bursts mark moves under way, not early (RESULTS.md).
      Still to do: post the answer in issue #3. Original note: plan registered 23 Dec (edges/plans/E189R2_minutes.md), code ready. Needs a
      machine that reaches data.binance.vision. Run `python3 -m edges.lead.e189r_minutes /home/user/data/btc1m`, write the verdict the plan fixes
      into RESULTS.md, answer Astra in issue #3. Nothing to tune. About 1 minute after the download.
- [ ] **Signal Lab forward review (weekly)**: read bot-state/siglab/signals.json; report per setup x market x trend side;
      if a muted cell has 30+ forward signals with avg > 0, unmute it in edges/siglab/priors.json; if a PAPER cell earns
      PROMISING/CONFIDENT, say so in RESULTS.md.
      LAST DONE 23 Dec 2026 = E192: FAIL, no cell passes. Next: about 6 Jan, or when a cell reaches 60 signals. Until then skip to the next idea.
- [ ] **Decide the gold S1-with-trend unmute (from E192)**: meets the written rule (38 signals, +0.12R, t 1.1) but is muted twice (own
      market and "everywhere"), so it needs a per-market exception in lab.prior(); run on a copy of bot-state, note in issue #3. Wording only, no plans.
- [ ] **Wait-for-a-pullback entry on lab signals (from E192, seen after the fact)**: entering 1.6 min late was ~0.04R better. New plan on signals
      after 23 Dec only: fixed 5 and 15 minute delays and a 0.25R limit entry, unfilled = 0, money in units of the risk at issue.
- [x] **Follow the BTC weekend move (from E172, 20 Dec)** — done as E175: FAIL on fresh 2019-22 data: fading CME gaps lost in 8 of 9 cells, i.e. the weekend move
  tended to continue. Register a NEW plan (follow the gap from the Sunday CME reopen, 1:1 bracket and 24h hold), use
  only weekends from 2019-2022 Binance data + forward weekends after 20 Dec 2026 (E172's 2022-26 sample is spent).
- [x] **Range fade only when the E168 model expects a QUIET 4h (bottom 20%) on gold/BTC** (owner's 5 markets; unlike
  E90 it uses the size model, not a raw vol filter): fade 15m closes beyond the 4h range, 1:1 ATR, owner-broker costs. Done as E176: FAIL (BTC gross small +, net < 0).
- [x] **Higher-timeframe filter** (from the 15 Nov BTC loss) — done as E154: FAIL: replay lab setups keeping only signals that agree with the
      4h AND daily trend (EMA50/200 of 4h and 20/50 of daily closes). Registered plan; mute/BACKTEST+ rule as E148.
- [ ] **Order-book data (free tardis.dev samples)**: tardis.dev publishes the first day of every month free (Binance
      BTCUSDT book snapshots, trades, liquidations). Test whether book imbalance predicts the next 15–60 minutes.
- [ ] **freqtrade-strategies** (github.com/freqtrade/freqtrade-strategies, 5.6k stars): port the 10 most-starred
      15m/1h strategies faithfully, run them through the lab scorer on BTC/ETH/SOL, report each, count every variant.
- [ ] **ccxt** for live data from more venues (Bybit, Kraken, Coinbase) when Binance is blocked on GitHub runners.
- [ ] **News + WATCH combination**: does the lab's breakout/pullback after a high-impact USD release behave differently
      (Forex Factory CSV in /home/user/data/ff or re-download from github.com/ehsanrs2/forexfactory-scraper)?

## Older queue (day-trading ideas, untested)
- [ ] **Maker-only versions of the fast near-misses**: the 15m scouts and 5m/15m panic bounce lost mainly to costs. Re-test
      with limit entries AND limit exits (maker 0.02% both sides, fill only when price trades through). New plan, new periods
      rule: discovery 2022–23, validation 2024, final 2025–26 — the final was seen before for the taker versions, so say so
      and require t ≥ 2.5.
- [ ] **Deribit options expiry (Fridays 08:00 UTC)**: does BTC/ETH drift toward max-pain / pin around weekly and monthly
      expiries? Deribit public trades/instruments give open interest by strike.
- [ ] **CME-hours weekend gap (BTC)**: Friday 21:00 → Sunday 22:00 UTC gap on Binance as a CME proxy; does the gap fill on
      Monday? (Gold's weekend gap fade failed in E3; crypto trades all weekend, so this is different.)
- [ ] **Asian-session range → London breakout** on ETH/SOL 15m (both directions, ATR stop), costs at maker entry.
- [ ] **Panic bounce + scout filter**: take H1 fills only when UpScout's probability is in its top 20%.
- [ ] **Volatility breakout both ways** when the scouts' big-move probability is high (straddle-like with perps).
- [x] **Cross-exchange funding divergence** on the same coin: failed 25 Dec 2026 (Binance vs Bybit, RESULTS.md last section). Dated bitcoin futures against the coin failed too. Look again only when funding or the 3-month basis pays over 10% a year for a month.
- [ ] **Gold and forex day ranges** with Twelve Data history (needs the owner's key as a secret; skip if absent).
- [ ] **Forward verdicts**: paper bot after 50 closed tickets per rule (incl. the watch-list rules added 8 Nov); scouts after
      500 scored calls (bot-state branch). These outrank new ideas once due.
- [ ] **BTC options positioning -> direction (needs ~3 months of the Options Recorder, from 21 Dec 2026)**: put/call OI and
      volume ratios, 10%-OTM skew, ATM IV and max-pain distance (edges/observer/options_rec.py, recorder/options_*.csv).
      Free history is <= 72 days (OKX) or tick-level only (Deribit), so it is recorded forward. Register the plan BEFORE
      opening the files; first look no earlier than 2027-03-21.
- [x] **High volume as a signal, any market:** failed 27 Dec 2026 (E242): it tells the size of the next move, not the side. Open only: one score of the coin bounce after a heavy falling hour, 28 Mar 2027, new hours only.
