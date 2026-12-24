/* A market-wide crash: a fifth or more of the coins fall sharply inside 30 minutes. The sums are those of the research script
   (trading-research/predict/scripts/forward_crash.py), checked against it bar by bar on real prices. No clock and no network here.
   A coin counts as falling when, at the close of a 5-minute candle,
     its last hour is down at least 8 times its usual hour (root mean square of the 30 days that ended an hour ago), and
     the share of that hour's trading that was market buying is in the lowest fifth of its own last 30 days.
   A coin needs 30 days of candles to count, at least 8 coins must count, and a fall counts for 30 minutes. */
export const CRASH = { times: 8, lowest: 0.2, share: 0.2, least: 8, days30: 8640, need: 2000, bars: 6 };
export const COINS = 'BTC ETH SOL BNB XRP DOGE ADA AVAX LINK LTC DOT TRX BCH NEAR ATOM ETC FIL APT ARB OP SUI INJ AAVE UNI PEPE WIF TIA SEI XLM TON ALGO ICP GRT MANA THETA EOS RUNE CRV SHIB VET FTM SAND FET AXS XTZ LDO DYDX GALA'.split(' ').map(c => c + 'USDT');
const CAP = 9216;                                             /* candles kept: 32 days */
export class Coin {
  first = 0; last = -1; private c = new Float64Array(CAP); private q = new Float64Array(CAP); private b = new Float64Array(CAP); private K = new Int32Array(CAP).fill(-1);
  /* k: number of the 5-minute candle since 1970, close, dollars traded, dollars bought at market */
  add(k: number, c: number, q: number, b: number) { if (!(c > 0) || k <= this.last - CAP) return; const i = k % CAP; this.K[i] = k; this.c[i] = c; this.q[i] = q; this.b[i] = b; if (!this.first || k < this.first) this.first = k; if (k > this.last) this.last = k; }
  /* log price, a hole of up to 3 candles filled with the price before it, as the script does */
  private x(k: number) { for (let j = k; j >= k - 3; j--) { const i = ((j % CAP) + CAP) % CAP; if (this.K[i] === j) return Math.log(this.c[i]); } return NaN; }
  private hour(k: number) { return k - 12 < this.first ? NaN : this.x(k) - this.x(k - 12); }
  private bought(k: number) { if (k - 11 < 0) return NaN; let q = 0, b = 0; for (let j = k - 11; j <= k; j++) { const i = j % CAP; if (this.K[i] === j) { q += this.q[i]; b += this.b[i]; } } return q > 0 ? b / q : NaN; }
  able(k: number) { return this.first > 0 && k >= Math.max(this.first, this.last - CAP + 1) + CRASH.days30 && k <= this.last; }
  usual(k: number) { let s = 0, n = 0; for (let j = k - 12; j > k - 12 - CRASH.days30; j--) { const m = this.hour(j); if (m === m) { s += m * m; n++; } } return n >= CRASH.need ? Math.sqrt(s / n) : NaN; }
  falling(k: number) { const m = this.hour(k); if (!(m < 0)) return false; const u = this.usual(k); if (!(m / u <= -CRASH.times)) return false; const now = this.bought(k); if (now !== now) return false;
    const v: number[] = []; for (let j = k - 1; j >= k - CRASH.days30; j--) { const s = this.bought(j); if (s === s) v.push(s); } if (v.length < CRASH.need) return false; v.sort((a, b) => a - b); const h = (v.length - 1) * CRASH.lowest, f = Math.floor(h), lo = v[f] + (h - f) * ((v[f + 1] ?? v[f]) - v[f]); return now <= lo; }
}
export class Market {
  coins = new Map<string, Coin>(); private hits = new Map<string, number[]>(); private seen = -1;
  coin(s: string) { let c = this.coins.get(s); if (!c) this.coins.set(s, c = new Coin()); return c; }
  /* call once for each candle number, in order, after its candles were added */
  step(k: number) { let of = 0; const falling: string[] = []; for (const [s, c] of this.coins) { const L = (this.hits.get(s) || []).filter(j => j > k - CRASH.bars); if (c.falling(k)) L.push(k); this.hits.set(s, L); if (c.able(k)) of++; if (L.length) falling.push(s); } this.seen = k; const share = of >= CRASH.least ? falling.length / of : 0; return { k, falling, of, share, crash: share >= CRASH.share }; }
}
/* what stands in the order book: dollars within 0.1%, 0.5% and 1% of the middle, and how far the answer reached on each side */
export function depth(bids: any[], asks: any[]) { const B = bids.map(r => [+r[0], +r[1]]), A = asks.map(r => [+r[0], +r[1]]); if (!B.length || !A.length || !(B[0][0] > 0) || !(A[0][0] > 0)) return null; const mid = (B[0][0] + A[0][0]) / 2, sum = (L: number[][], w: number) => Math.round(L.filter(r => Math.abs(r[0] / mid - 1) <= w + 1e-12).reduce((s, r) => s + r[0] * r[1], 0)), far = (L: number[][]) => +(Math.abs(L[L.length - 1][0] / mid - 1) * 100).toFixed(3);
  return { bid: B[0][0], ask: A[0][0], bid_usd: Math.round(B[0][0] * B[0][1]), ask_usd: Math.round(A[0][0] * A[0][1]), b: [.001, .005, .01].map(w => sum(B, w)), a: [.001, .005, .01].map(w => sum(A, w)), far: [far(B), far(A)] }; }
