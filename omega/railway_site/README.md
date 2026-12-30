# OMEGA site on Railway
`source.ts` is the readable start; `index.tsx` is the packed copy that runs (the same code without spare spaces). Railway starts a
short loader that fetches `index.tsx` at one exact commit, checks its fingerprint, keeps a copy on the volume and runs it.
It serves the app, the progress board and OMEGA Prime, records the market, and passes `/live` on to the Live API.
No secrets here: the owner's password and tokens are variables in Railway.

| Files | What |
|---|---|
| `alarm_core.ts` | the alarm's rules, with no clock or network: past days are replayed through the code that runs live |
| `alarm_site.ts`, `alarm_page.ts` | asks for prices every minute, logs, wakes the paper bot, chooses at most three phone alerts a day, page `/alarm` |
| `range_core.ts`, `range_models.ts`, `range/` | the next hour's likely range (how far, never which way) and how it was learned |
| `next_core.ts`, `next_site.ts`, `next_page.ts`, `calendar.ts` | what is due next in each market, page `/next` |
| `why_it_moved.mjs`, `why_site.ts` | "Why it moved": what was on record at an unusual 5-minute move. The first is the research's own file, unchanged; the second gathers its inputs. A test |
| `gold_core.ts`, `gold_site.ts` | the gold watcher: two tested readings checked after every 5-minute candle, sent as PAPER alerts, each followed and scored. `/watch/gold.json` |
| `crash_core.ts`, `crash_site.ts` | when many coins fall sharply at once, saves each coin's real buying and selling prices (`/download/crash.csv`) |

Change notes, 6.5.126 (24 December 2026)
- Every page fills itself with no key and no token. The Live API has open, read-only prices at `/open/board`, `/open/quote`, `/open/candles`: Hyperliquid contracts (EUR, GBP, JPY, gold, silver, platinum, palladium and three crosses) and Frankfurter's once-a-day central bank rates, with their date, for every other pair.
- Never shown openly, because their terms don't allow it: Binance, Bybit, OKX, Swissquote, Yahoo, Twelve Data. The app reads Binance from the owner's own browser.
- `/open/*`, `/bots/feed`, `/assets*`, `/watch/now.json`, `/watch/next.json` and `/alarms.json` need no password. Saved exchange data still does.
- The Signal Auditor still needs the owner's token: it writes to the owner's own server.
- A CREED setup stays confirmed for up to four days in the engine. The Scanner, Home and Intelligence now drop it once price has traded at its stop or target, moved further from the entry than the stop distance, or a day has passed (`OMEGA_OVER`). On real candles of Nov 23 to Dec 24, 89 of 113 hourly looks with a confirmed setup were already past it.
- Gold in the Scanner is read from the gold contract, as on the Forex page. PAXG is used for the monthly and weekly view, and for everything only if the contract doesn't answer.
- CREED's logic is unchanged. Only words around it changed (`kits/original/tools/creedwords.js` proves it).

Change notes, 24 December 2026
- Phone alerts are messages waiting at `/watch/phone.json`; the Live API's `/alerts/alarm` sends them to the owner's own private chat only.
- One false price no longer sounds the alarm, neither going nor coming back, and cannot stretch the day's high or low.
- The range is shown for bitcoin and ether, whose test prices come from the exchange OMEGA reads. The euro, pound, yen, gold and silver were
  tested on other makers' prices, so they are checked quietly for 300 hours first and show only if they hold.
- The note before big events (60 minutes before) is a choice, NOT a tested window. The spread note (30 minutes after) is backed by the test.
- The official dates (`calendar.ts`, to July 2027) win over the weekly calendar. Refresh monthly; relearn the range every three months.
- Not built, because it was not in the brief: anything that says up, down, buy or sell. Every such rule failed its test.

## 24 December, debugging round (in the private build with OMEGA 6.5.126)
- The alarm line only joins alarms of the same kind: a coin's five-minute jolt is no longer told as part of the day's move.
- The next-hour range is worked out as soon as a late partner market's candle arrives, instead of being missing for that hour.
- Known and left: the US labor office refuses an address after 25 questions a day. OMEGA asks about six times, but Railway's address is shared, so it can be refused. It asks again four hours later.

## 25 December 2026, "Why it moved" (private build with OMEGA 6.5.127, not live)
Every 5 minutes, 2 minutes after the window ends, for bitcoin, gold, euro, pound and US500: a move at least 6 times the middle of the last 20 at the same clock time makes a card. It is a test and never says which way next.

| Input | Read from | When it is "not available" |
|---|---|---|
| 5-minute moves | the alarm's minute prices, one source per move; usual from 28 days of 5-minute closes | no price, or fewer than 10 earlier days. Shut markets are left out, not missing |
| US30 | nothing: no free source gives the Dow index | always. US500's "US shares as a whole" can then never be named |
| Scheduled news | the official dates and the weekly calendar, high impact only | weekly calendar not read for 2 days |
| Bitcoin buys minus sells, dollars | Binance futures 5-minute candles: 2 x taker buy quote volume - quote volume, every trade counted. 28 days are read at each start | Binance doesn't answer |
| Forced closes by side, dollars | `min.liqL/liqS` (Binance) + `vlq` (Bybit, OKX). liqL and side -1 = people who bet on a rise. Line: top 2 in 100 of both sides' 5-minute windows of the past week | under 3 days of record, or one exchange not heard for all 5 minutes |
| Orders waiting within 0.25% | OKX full book every 5 minutes, as in the research. Usual: same hour, quarter-hour readings, at least 20 (about 5 days). Kept in `ser` as `book25_btc` | still learning, OKX silent, or the list ends before 0.25% |

- Saved in two small tables on the volume OMEGA already has: `why` (each card, with the price 4 hours later and the 4-hour high to low against its usual) and `whyo` (ordinary moments, one short row per market each 5 minutes, about 13 MB a year, kept 400 days). No new service.
- The score is at `/watch/page.json`, `why.score`: each name at big moves against ordinary moments of the same clock time, counting only moments when that input was available. Judged after 60 big moves, or 1 March 2027 if later.
- When a card exists for the alarm's own jolt, the alarm's line says what was on record instead of its guess that a headline is likely.
- NOT used: the cloud recorder's `taker_buy` and `taker_sell`. They hold one finished 5-minute bucket of OKX per 15-minute run, in contracts. Nothing in the app, the site, the Live API or the bots reads them; only `edges/lead/e170_book.py` did (its buy share).

## 26 December 2026, OMEGA 6.5.128
- New page `/trade-review` (Astra's idea, `trade_review.html`): entry, stop and TP1 to TP3 of a paper trade, what it risks and what it would cost. Paper only, saves in the browser, sends nothing.
- Christmas Day and New Year's Day now say which markets are closed, because crypto trades on. A market that can't be compared in a quiet hour is named as such.
- The board no longer scrolls sideways on a phone. App: see `kits/original/s131_test.js`; saved data across the update: `kits/original/upgrade_test.js`.
- `index.tsx` was changed in place for this release (strings, fingerprints and the review page), not repacked.
- Way back: the site deployment of 6.5.127, or loader COMMIT f6d5d457 with HASH 6d74e654.

## 26 December 2026, evening: "Where is this move?" (site only, the app stays 6.5.128)
- New page `/move` (`move.html`): market and chart, direction of the present run, its share of a usual finished move, early / middle / late / past usual, and whether it has stalled. Links on Home and Signals.
- Trade Review has a new part 05: how much of a usual move had run at the entry, best profit, what was given back, and what staying after the turn did.
- Both use `move_core.js`, the same sums as `trading-research/late_exit/scripts/late.py` (compared on 181,835 real candles, no difference). It describes a move and is NOT a buy or sell signal: the test found no profit in it.
- Prices are read by the visitor's own browser: gold, silver, euro, pound and yen from `/live/open/candles`, coins from Binance with Hyperliquid as second source, US500 from Hyperliquid. US30 has no free source and says "not read". So does a chart with fewer than 50 finished moves.
- After changing `move_core.js`, `move.html` or `trade_review.html`, run `build_trade_review.py`, then `tests/test_move.cjs`, `test_trade_review.cjs` and `test_trade_review_math.cjs`.
- Way back: the site deployment of 6.5.128, or loader COMMIT b4e12843 with HASH 868d24b0.

## All markets, Dec 27, 2026
- New page `/markets` (`markets.html`): coins, stocks, indexes and funds, metals and energy, currencies and seven private companies, each with its price and change; a tap opens a chart. The visitor's browser reads Hyperliquid, and Binance's spot list on a tap. Links on Home and Signals. Prices only, not a signal.
- `/markets/rates.json`: the day's currency rates (Frankfurter, central banks), read by the server at most twice an hour. If the server has none, the browser asks Frankfurter itself.
- After changing the page: `python3 build_markets.py`, then `node tests/test_markets_page.cjs` (needs jsdom; JSDOM=path).
- The site now serves the newer Prime page (pull request 16: display settings, stress test, CSV export). The app itself is still 6.5.128.
- Way back: the site deployment of Dec 26, or loader COMMIT e0d1ab09 with HASH 1d041191.

## 30 December 2026: the gold watcher (paper alerts, the app stays 6.5.128)
- At the owner's request it says buy or sell, on paper only: entry, stop, TP1 to TP3 (guide), why, and the running total after costs. No order, no account.
- Tested on 2006 to Oct 2026: 2,131 trades, about half won, wins 1.2 times losses, 17 of 21 years up. Promising, NOT proven: it falls short of the bar set for the number of ideas tried.
- The 9:30 rule (trading-research/gold_open_momentum) runs beside it, on paper to be judged on new days: 9:00 to 9:29 AM Trinidad over 0.30%, same way at 9:30, stop at the other end, out at 4 PM. It has NOT passed (about +0.5 to 0.8 a trade at 0.01, t about 1; flat in US winter time).
- The break after a flat day (trading-research/top_traders, R3) is heard trade by trade from the exchange stream (`tick`), so its alert leaves about a second after the level goes; the 5-minute look catches what the stream missed. The live code gives the same 737 and 1,642 past trades as the research. NOT proven: about zero in 2017 to 2021. A minute late costs about a quarter of it. Two readings of one move are named as one move.
- Live rules and research rules give the same 2,142 past signals. Three alerts a day at most; a setup older than 11 minutes is not sent; closed at 4:55 PM New York.
- `index.tsx` was changed in place. Test: `bun tests/test_gold.ts`.
- Way back: loader COMMIT b066082d8007021188647f1c44f286b25dae2b95 with HASH 69ad6257b930c1fdff5728c5e2eec4654f71eabbbc02aa847fe248c3c4034a7b.
- Later that day: the flat-day alert also says that the rule lost money on a second price source (E256). Words only, no rule or timing changed.
- Way back: loader COMMIT 085fa8b61e8eb4e7b0f1a7fb1d36786fd6ff90ae with HASH 19b9dc52afabc803db19e1ad06a62111965e0ffa3255b081465d29d0ed9be411.
