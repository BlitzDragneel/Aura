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
