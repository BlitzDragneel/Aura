# OMEGA v6.5.124: live recording when an exchange does not answer

Found on the live page on 23 Dec 2026, reproduced in `s124_test.js`, then fixed. CREED's engine is byte-identical.

1. **Slow switch.** When Binance connected but sent nothing, the recorder took 129 seconds to try OKX. It now takes 26 in the same test.
2. **Stuck.** With neither exchange sending trades, it sat on "Connecting…" and tried only once in 10 minutes. It now tries 9 times and says that neither is answering.
3. **Silent stream.** An OKX connection that answered pings but sent no trades was kept. It is now replaced when Bitcoin or Ethereum is on the list.
4. **Fewer holes.** On OKX it left every 15 minutes to test Binance (8 times in 70 minutes). It now waits longer after each silent test, up to 4 hours (2 times in 70 minutes).
5. **Large orders** are now marked on OKX too, using OKX's own volume when Binance gives none.
6. **Home** no longer shows "Weakest: ." when few markets have been read.

Tests: s124 16 of 16 (fails on 6.5.123); the other 29 sets pass. Not tested: a real phone, real exchange streams.
