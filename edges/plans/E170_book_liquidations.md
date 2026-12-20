# E170 Order book, liquidations, open interest and funding -> direction (owner, 20 Dec: "do the order book liquidation test")
Data: the bots' Recorder (bot-state recorder/*.csv), a snapshot every 15 minutes, 17 Nov - 20 Dec 2026, for BTCUSD,
XAUUSD, XAGUSD (perp book depth within 0.25/0.5/1% of price, open interest, funding, liquidations; BTC also taker
buy/sell and long/short ratio). NAS100/US30 have price only: excluded. 33 days: this is a SHORT sample; a pass here
only starts a forward test, it is not a trade signal.
Return: the recorder's own price, from the snapshot to the snapshot 1h / 4h later (must exist within +-5 min).
Trades: sampled without overlap (every 4th snapshot for 1h, every 16th for 4h); cost per round trip BTC 0.14%,
gold 0.04%, silver 0.08% (taker; the owner's broker is cheaper, reported separately as gross).
Rules, direction fixed now (+1 = buy):
 H1 book: imbalance within 0.5% (bid-ask)/(bid+ask) > its 70th pct of the past 3 days -> buy, < 30th pct -> sell.
 H1b same at 0.25%.  H1c same at 1%.
 H2 liquidation fade: in the last hour long liquidations USD > 2x short and > the past 3 days' 80th pct of total
    liquidations -> buy (forced sellers done); the mirror -> sell.
 H3 open interest: OI change last 1h > its 80th pct (new positions) -> follow the last hour's price move; OI change < 20th
    pct (positions closing) -> fade it.
 H4 funding: funding > its 80th pct of the past 7 days -> sell; < 20th pct -> buy (crowding).
 H5 taker flow (BTC): last-15m taker buy/(buy+sell) > 70th pct of past 3 days -> buy, < 30th -> sell.
 H6 long/short ratio (BTC): ratio > 80th pct -> sell (crowd long), < 20th -> buy.
 H7 at big-move moments: snapshots where the E168 model (trained only on candles before 17 Nov) is in its top 5%:
    side = sign of the H1 imbalance (0.5%); report n and result (too few for pass/fail).
Periods: discovery 17 Nov - 3 Dec, validation 4 - 11 Dec, final 12 - 20 Dec.
Pass (rule x market x horizon): FINAL mean net > 0 with day-clustered t >= 2, VALIDATION > 0, DISCOVERY > 0. With 3*8*2
cells tested, ~2 will look good by luck: anything passing goes to a FORWARD paper record (no channel) until it repeats
on 30+ new days. Every cell is logged.
