/* The gold watcher's rules, with no clock and no network, so past days run through the same code as live ones.
   Two readings from the blind practice, tested on 2006 to Oct 2026 (trading-research/gold_bot/PLAN_WATCHER.md): "practice, promising", NOT proven.
   A day runs 5 PM to 5 PM New York. bar = [start in ms, open, high, low, close]. Only finished 5-minute candles count. */
export type Bar = [number, number, number, number, number];
export type Day = { k: number, o: number, h: number, l: number, c: number };
export type Ctx = { R: number, s10: number, c10: number, lo3: number, hi3: number };
export type Sig = { t: number, s: 1 | -1, kind: 'day' | 'edge', p: number, open: number, hi: number, lo: number };
export const OPEN = { from: 13 * 60, at: 13 * 60 + 30, out: 20 * 60, range: 0.30, tp: [1, 2, 3] };   /* the 9:30 rule, minutes of the day in UTC: 9:00, 9:30 and 4:00 PM in Trinidad, all year */
export const RULE = { big: 0.85, near: 0.20, stop: 0.5, tp: [1, 1.5, 2.5], from: 180, to: 720, end: 1320, out: 1435 };
const M = 60e3, NY = new Intl.DateTimeFormat('en-US', { timeZone: 'America/New_York', hourCycle: 'h23', year: 'numeric', month: 'numeric', day: 'numeric', hour: 'numeric', minute: 'numeric' }), OFF = new Map<number, number>();
/* New York's distance from UTC, asked once an hour of data */
const off = (t: number) => { const h = Math.floor(t / 3600e3); let v = OFF.get(h); if (v === undefined) { const p: any = {}; for (const x of NY.formatToParts(h * 3600e3)) p[x.type] = +x.value; v = Date.UTC(p.year, p.month - 1, p.day, p.hour, p.minute) - h * 3600e3; if (OFF.size > 5e3) OFF.clear(); OFF.set(h, v); } return v; };
/* which trading day a moment belongs to, and how many minutes of it have gone */
export const dayOf = (t: number) => Math.floor((t + off(t) + 7 * 3600e3) / 864e5), minOf = (t: number) => Math.floor(((t + off(t) + 7 * 3600e3) % 864e5) / M);
export const weekday = (k: number) => (k + 3) % 7 < 5;
/* days on which spot gold is shut although the contract trades on: 25 December, 1 January, Good Friday */
const EASTER = (y: number) => { const a = y % 19, b = Math.floor(y / 100), c = y % 100, d = Math.floor(b / 4), e = b % 4, f = Math.floor((b + 8) / 25), g = Math.floor((b - f + 1) / 3), h = (19 * a + b - d - g + 15) % 30, i = Math.floor(c / 4), k = c % 4, l = (32 + 2 * e + 2 * i - h - k) % 7, m = Math.floor((a + 11 * h + 22 * l) / 451), q = h + l - 7 * m + 114; return Date.UTC(y, Math.floor(q / 31) - 1, q % 31 + 1) / 864e5; };
export const shut = (k: number) => { const d = new Date(k * 864e5), m = d.getUTCMonth(), n = d.getUTCDate(); return (m === 11 && n === 25) || (m === 0 && n === 1) || k === EASTER(d.getUTCFullYear()) - 2; };
export const tradingDay = (k: number) => weekday(k) && !shut(k);
export function days(B: Bar[]): Day[] { const D = new Map<number, Day>(); for (const [t, o, h, l, c] of B) { const k = dayOf(t); if (!tradingDay(k)) continue; const d = D.get(k); if (!d) D.set(k, { k, o, h, l, c }); else { if (h > d.h) d.h = h; if (l < d.l) d.l = l; d.c = c; } } return [...D.values()].sort((a, b) => a.k - b.k); }
/* what was known before day k opened: a normal day's move, the 10-day trend, the last three days' edges */
export function ctx(D: Day[], k: number): Ctx | null { const P = D.filter(d => d.k < k); if (P.length < 20) return null; const n = P.length, c = P[n - 1].c, av = (a: number[]) => a.reduce((x, y) => x + y, 0) / a.length, L = P.slice(-3); return { R: av(P.slice(-20).map(d => d.h - d.l)), s10: c - av(P.slice(-10).map(d => d.c)), c10: c - P[n - 11].c, lo3: Math.min(...L.map(d => d.l)), hi3: Math.max(...L.map(d => d.h)) }; }
/* the break after a flat day (trading-research/top_traders, R3): yesterday closed within a quarter of N of the close before it. N = 20-day average true range.
   then the first break of yesterday's high or low is joined, stop half of N away, out at the close. on paper, not proven */
export const FLAT = { flat: 0.25, stop: 0.5, tp: [1, 1.5, 2.5], from: 60, to: 1430 };
export function flat(D: Day[], k: number): { N: number, hi: number, lo: number, ok: boolean, moved: number } | null { const P = D.filter(d => d.k < k); if (P.length < 21) return null; const n = P.length, T = P.slice(-20).map((d, i) => { const c = P[n - 21 + i].c; return Math.max(d.h, c) - Math.min(d.l, c); }), N = T.reduce((x, y) => x + y, 0) / 20, y = P[n - 1], moved = Math.abs(y.c - P[n - 2].c); return { N, hi: y.h, lo: y.l, ok: moved <= FLAT.flat * N, moved }; }
/* the first candle that touches either edge. both in one candle: no trade */
export function firstBreak(B: Bar[], hi: number, lo: number): { t: number, s: 1 | -1, p: number } | null { for (const [t, o, h, l] of B) { const u = h >= hi, d = l <= lo; if (u && d) return null; if (u) return { t, s: 1, p: Math.max(hi, o) }; if (d) return { t, s: -1, p: Math.min(lo, o) }; } return null; }
export const trend = (x: Ctx) => x.s10 > 0 && x.c10 > 0 ? 1 : x.s10 < 0 && x.c10 < 0 ? -1 : 0;
/* one day's finished 5-minute candles, in order: every reading it gave, at most one of each kind. tt = minutes of the day in Trinidad (UTC-4) */
export function scan(B: Bar[], x: Ctx): Sig[] { const out: Sig[] = []; if (!B.length || !(x.R > 0)) return out; const O = B[0][1], tr = trend(x); let H = -1e18, L = 1e18, pH = -1e18, pL = 1e18, g1 = false, g2 = false;
  for (const [t, , h, l, c] of B) { if (h > H) H = h; if (l < L) L = l; const m = minOf(t) + 4, tt = (((t / M + 4 - 240) % 1440) + 1440) % 1440;
    if (m < RULE.end) { const mv = c - O, s = mv > 0 ? 1 : -1, put = (s: 1 | -1, kind: Sig['kind']) => out.push({ t: t + 5 * M, s, kind, p: c, open: O, hi: H, lo: L });
      if (!g1 && Math.abs(mv) >= RULE.big * x.R && (s > 0 ? H - c : c - L) <= RULE.near * x.R && tr !== -s) { g1 = true; put(s as 1 | -1, 'day'); }
      if (!g1 && !g2 && tr && tt >= RULE.from && tt < RULE.to && (tr < 0 ? c < x.lo3 && c < pL : c > x.hi3 && c > pH)) { g2 = true; put(tr as 1 | -1, 'edge'); } }
    pH = H; pL = L; } return out; }
/* costs of an Exness standard account, in 1/10,000 of the price: spread 0.6, slipping 0.15 on a market order, 0.7 on a stop */
export const cost = (p: number, stop: boolean) => p * 1e-4 * (0.6 + 0.15 + (stop ? 0.7 : 0.15));
/* the 9:30 AM rule (trading-research/gold_open_momentum): the 9:00 to 9:29 candles in, a side and a stop out. not passed: on paper to be judged on new days */
export function opening(B: Bar[]): { s: 1 | -1 | 0, stop: number, range: number, o: number, c: number } | null { if (B.length < 28) return null; const o = B[0][1], c = B[B.length - 1][4], h = Math.max(...B.map(b => b[2])), l = Math.min(...B.map(b => b[3])), range = (h / l - 1) * 100, s = range > OPEN.range ? (c > o ? 1 : c < o ? -1 : 0) : 0; return { s, stop: s > 0 ? l : h, range, o, c }; }
export type Open = { s: number, entry: number, stop: number, best: number, worst: number };
/* follows an open paper trade through 1-minute candles. the stop counts first when a candle touches both */
export function follow(o: Open, B: Bar[], until: number): { out: number, why: 'stop' | 'close', t: number } | null { for (const [t, op, h, l, c] of B) { if (t >= until) return { out: op, why: 'close', t }; if (o.s * (op - o.stop) <= 0) { return { out: op, why: 'stop', t }; } if (o.s > 0 ? l <= o.stop : h >= o.stop) return { out: o.stop, why: 'stop', t }; const b = o.s > 0 ? h - o.entry : o.entry - l, w = o.s > 0 ? o.entry - l : h - o.entry; if (b > o.best) o.best = b; if (w > o.worst) o.worst = w; if (t + M >= until) return { out: c, why: 'close', t: t + M }; } return null; }
// Trade-price bars only. The watcher skips partial entry and ambiguous stop bars.
export function excursion(o: Open, out: number, stopped: boolean) {
  const gross = o.s * (out - o.entry);
  const peak = Math.max(0, o.best, gross);
  const fees = cost(o.entry, stopped);
  return { peak, gross, fees, net: gross - fees, giveback: peak - gross };
}
export function summary(o: Open, out: number, stopped: boolean) {
  const x = excursion(o, out, stopped);
  const amount = (v: number) => (v < 0 ? '-$' : '$') + Math.abs(v).toFixed(2);
  return [
    'XAUUSDT paper estimate at 0.01 lot',
    'Best observed gross gain ' + amount(x.peak) + ' (completed bars only)',
    'Gross at exit ' + amount(x.gross) + ' | Estimated costs ' + amount(x.fees),
    'Drop from peak to exit ' + amount(x.giveback) + ' before costs',
    'The peak is a reference, not a guaranteed fill.'
  ].join('\n');
}
export function reason(a: { s: number, usd: number, why: string, best: number, risk: number, mins: number, news?: string | null, end?: string }): string {
  const news = a.news ? ' ' + a.news + ' came out while it was open.' : '';
  const exit = a.why === 'stop' ? 'The paper stop was reached.' : 'The scheduled exit was reached.';
  if (a.usd < 0 && a.best > 0) return exit + ' The trade was ahead, then gave it all back after costs.' + news;
  return exit + news;
}
