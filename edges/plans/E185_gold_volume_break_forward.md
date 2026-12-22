# E185 Forward paper test: gold 1h volume breakout (E183 rule A2, frozen 22 Dec 2026)
Why: E183 gold +0.209R (212 trades, Dec 2025-Nov 2026; picked among many cells) and E184 older gold +0.117R (208 trades, Aug 2024-
Dec 2025, t 1.69: missed its pass mark of 2). A lead, not an edge.
Rule unchanged: range = previous 8 closed hourly bars, height <= 3 ATR(14 before the range); close outside it; volume >= 2x the
range's mean; stop at the far side (at least 0.5 ATR); target 2R; out after 24 h; one trade at a time. Volume from OKX XAU-USDT-SWAP
(history used Binance and COMEX: a known difference). Fill = first minute after the bot saw it; 0.20 spread. Void if price had
already passed stop or target.
Ledger: bot-state siglab/volbreak.json, every signal, independent of the practice account's limits.
Judge once, at 100 closed trades: pass = mean R > 0.05 and week-clustered t >= 2. Before that no signal goes to Telegram. No tuning.
