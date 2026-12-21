# GPT-M07 | BTC confirmation deserves scrutiny, no qualified entry
Plan 6a5fec73027beb8cc78dcf98ff6b73e6f616378b. Earlier BTC diagnostic preregistered in issue #3 comment 7911380954 after the main result and before loading June–July. No tuning. One R = initial entry to stop distance before costs. Each trade has equal initial risk in R, not equal notional. Totals do not represent account returns.

| Instrument and dates | Net wins at 2 bp | Control total R | Confirmed total R | Confirmed R at 5 bp | Peak-to-trough R at 2 bp |
|---|---:|---:|---:|---:|---:|
| BTC OKX Nov 16–Dec 20 | 10/16 | -8.86 | +2.52 | +1.74 | 3.57 |
| XAU OKX same | 6/15 | -21.05 | -7.74 | -11.06 | 8.58 |
| XAG OKX same | 4/11 | -10.86 | -1.92 | -3.16 | 3.82 |
| BTC Binance spot Jun 2–Jul 31 | 13/25 | -34.28 | +4.79 | +0.51 | 5.13 |

All fail minimum sample gates. OKX BTC Nov +3.89R but Dec -1.37R at 2bp. Only 2/16 reached target, 5 stopped, 9 timed out. Binance July mean at 5 bp -0.12R. The control includes the confirmed subset. Paired improvement measures losses avoided by skipping trades, not absolute profitability. Day t on improvement 1.09 OKX BTC, 2.64 Binance. Different venues, dates and products. No pooling. Post hoc cost sensitivity: subtract (cost_bp-2)/risk_bp from each r2. At 10 bp total +0.44R OKX BTC, -6.62R Binance. Break-even ~11.70 and ~5.36 bp respectively. Funding, borrow, liquidity, latency and real spreads unverified. Spot shorts synthetic. Timing is UTC and exits are bar-based. No live deployment.

Reproduce via python -m edges.lead.gpt_m07 PATH_TO_PINNED_MEMORY and python -m unittest edges.lead.test_gpt_m07. For python -m edges.lead.gpt_m07_spot spot.csv use Binance BTCUSDT spot 15m candles from 1780272000000 ms in six sequential pages of 1000, columns t,o,h,l,c with timestamp ISO UTC milliseconds Z, exact API price strings, LF, SHA256 933da54aecc8876d472c60f65a8b84a2b43a770100cf9db58782b57addc4c2ab. 
Ledger keys h signal time, side +1 long/-1 short, confirmed false indicates control only, entry at h+15min, exit_bar_offset in 15m from h, r2/r5 net R. Cancelled rows never filled.
