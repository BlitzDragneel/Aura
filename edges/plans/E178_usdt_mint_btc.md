# E178 Large Tether (USDT) mints on Ethereum -> BTC over the next hours
Belief tested: "when Tether prints, BTC goes up". Daily stablecoin supply was tested (E63-E70, E166); discrete mint
EVENTS at their exact time were not.
Data: Etherscan logs of the USDT contract (0xdAC17F958D2ee523a2206206994597C13D831ec7), event Issue(uint256)
(topic0 0xcb8241adb0c3fdb35b70c24ce35c5eb0c17af7431c99f827d44a445ca624176a), 2022-06-11 -> now; amount >= 100M USDT.
Tron mints are not covered (limitation; Ethereum only). Mints within 4h of the previous one are merged (first kept).
BTC: candle memory 15m frame (seed + bot-state).
Entry: open of the first 15m bar starting >= 15 minutes after the mint block time (detection lag). Long only.
Holds: H4 = 16 bars, H24 = 96 bars. Net = return - owner spread (USD 10 / entry price).
Baseline: the mean H-return of all 15m bars in the same period (drift), subtracted per event for the t-test.
Periods: discovery 2022-06-11..2024-06-30, validation 2024-07-01..2025-06-30, final 2025-07-01..end.
Hold chosen on discovery (higher mean excess). Pass: chosen hold, in validation AND final: >= 20 events, mean net > 0,
mean excess over drift > 0 with t >= 2 (events are days apart; plain t on events).
