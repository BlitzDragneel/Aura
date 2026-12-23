# OMEGA v6.5.122 — Trade recorder (free live market orders and volume), two data faults fixed

**Trade recorder**, first card on **Live market data** (`window.OMEGA_TAPE`, source `tape122.js`)
- Off until **Start recording** is pressed; after that it resumes whenever the app opens. Default markets: Bitcoin, gold, silver. Also ETH, SOL, XRP, BNB, DOGE.
- One row per minute per market: open/high/low/close, dollars bought and sold **at market**, trades, large single orders (0.002% of the market's 24-hour volume, at least 10,000 USD), largest order each side, liquidations (at least), seconds really heard, source.
- Live trades: Binance USD-M futures (`/market/stream`, aggTrade + forceOrder). Two failed tries: OKX perpetual for 15 minutes, contract size read from OKX, never assumed. A minute never mixes sources.
- Missed minutes (7 days back) come from Binance 1-minute candles, which carry the buy/sell split. Large orders and liquidations stay blank for them.
- Every half hour recorded minutes are compared with those candles; more than 2% off is replaced and counted. The match is shown on the card.
- Wi-Fi only by default; data used today is shown. Kept 90 days on the device. CSV export: 1, 7, 30 or 90 days of minutes, and large orders.
- One Autopilot job, `tape`, every 30 minutes. Information only: no votes, no signals, no orders. E189-E191 found this data does not call direction after costs.
- Lighter than the Market Watch recorder retired in v6.5.109 (25 coins, order books, second-by-second rows, which made phones stick).

**Faults fixed**
1. When Binance did not answer, gold/silver candles from OKX or the Live API went out with "0" bought at market. The history store kept that as "nobody bought", and the cockpit showed 0.0% aggressive buying with all-red volume. Now unknown: stored blank, drawn grey, shown as a dash. History already stored with zeros is not repaired: re-download gold/silver months if they were filled through the fallback.
2. A liquidation in a market whose stored positioning record was not loaded yet replaced it with an empty one, losing its funding and open-interest history (open interest can only be re-fetched 30 days back). It is loaded first now.

**Size:** page markup indentation and style-sheet comments removed (about 25 KB) to stay under the app's own 2.8 MB limit (s109). About 1 KB is left, so the next feature needs room made first.

**CREED:** its module is byte-identical to v6.5.121. Build: `python3 patch122.py <v6.5.121> <out>`. Test: `s122_test.js`.

**Not verified:** a real phone, and the real exchanges (this build machine's network does not allow them). The pretend exchange follows the exchanges' published message formats.

## Cloud recorder (`edges/observer/recorder.py`), separate from the app
OKX returns at most 100 liquidations per answer and only one answer was read. 607 of 3,544 Bitcoin rows (17%), 25 gold and 2 silver rows from 17 Nov to 23 Dec 2026 sit exactly at 100, so their counts and sums are minimums, in the busiest spells. E170's liquidation tests used those columns. It now pages back to the start of the 15 minutes. Tests: `edges/observer/test_recorder.py` (8). The paging marker is from OKX's documented style but was not tried against OKX from here; if OKX ignores it, the recorder keeps the first 100 as before and says so in the log.
