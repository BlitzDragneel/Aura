/* The next hour's likely range: how far, never which way. No clock, network or database here, so the past is scored by the code that runs live.
   Design and marks: trading-research/where_when/OMEGA_RANGE_DESIGN.md. T is the minute an hour ended (UTC milliseconds / 60000). */
import { weekend, dayOf } from './alarm_core.ts';
export type Tree = { f: number[], x: number[], l: number[], r: number[], v: number[] };          // split i: feature f, x or less goes to l, else r. below zero is leaf -(k)-1
export type Model = { trees: Tree[], reach: number[], side: number[], until: string, rel: string[], test: { n: number, in50: number, in80: number, hit?: number[] } };
export const REL: Record<string, string[]> = { BTCUSDT: ['ETHUSDT'], ETHUSDT: ['BTCUSDT'], 'xyz:EUR': ['xyz:GBP', 'xyz:JPY'], 'xyz:GBP': ['xyz:EUR', 'xyz:JPY'], 'xyz:JPY': ['xyz:EUR', 'xyz:GBP'], XAGUSDT: ['XAUUSDT', 'xyz:EUR'], XAUUSDT: ['XAGUSDT', 'xyz:EUR'] };
const coin = (id: string) => /USDT$/.test(id) && !/^XA/.test(id);
/* currencies and metals: the hour of the New York close and the weekend are left out, as in the test */
export const openHour = (id: string, T: number) => { if (coin(id)) return true; const a = T - 60; if (weekend(a)) return false; const d = dayOf(a), e = dayOf(a - 60); return d === e; };
export class Hours {
  T: number[] = []; h: number[] = []; l: number[] = []; c: number[] = []; rg: number[] = []; sum: number[] = [0]; day: number[] = []; hs: number[] = []; ls: number[] = []; op: number[] = []; adr: number[] = []; past: number[] = []; week = new Map<number, number[]>(); days: number[] = [];
  constructor(public id: string) { }
  add(T: number, h: number, l: number, c: number) { const n = this.T.length; if (!(c > 0) || !(h >= l) || !(l > 0) || (n && T <= this.T[n - 1]) || !openHour(this.id, T)) return false; h = Math.log(h); l = Math.log(l); c = Math.log(c);
    const pc = n ? this.c[n - 1] : c, rg = Math.max(h, pc) - Math.min(l, pc), d = coin(this.id) ? Math.floor((T - 1) / 1440) : dayOf(T - 1); this.T.push(T); this.h.push(h); this.l.push(l); this.c.push(c); this.rg.push(rg); this.sum.push(this.sum[n] + rg); this.day.push(d);
    if (n && this.day[n - 1] === d) { this.hs.push(Math.max(this.hs[n - 1], h)); this.ls.push(Math.min(this.ls[n - 1], l)); this.op.push(this.op[n - 1]); this.adr.push(this.adr[n - 1]); } else { if (n) this.days.push(this.hs[n - 1] - this.ls[n - 1]); const q = this.days.slice(-20); this.hs.push(h); this.ls.push(l); this.op.push(pc); this.adr.push(q.length >= 10 ? q.reduce((a, b) => a + b, 0) / q.length : NaN); }
    /* how far the hour before this one reached, kept by hour of the week */
    if (n) { const k = Math.floor(this.T[n - 1] / 60) % 168, w = this.week.get(k) || []; w.push(Math.max(h - pc, pc - l, 0)); if (w.length > 9) w.shift(); this.week.set(k, w); } const w = this.week.get(Math.floor(T / 60) % 168) || []; this.past.push(w.length >= 4 ? w.reduce((a, b) => a + b, 0) / w.length : NaN); return true; }
  mean(i: number, k: number, min: number) { const n = Math.min(k, i + 1); return n >= min ? (this.sum[i + 1] - this.sum[i + 1 - n]) / n : NaN; }
  v(i: number, k: number) { return Math.log(this.mean(i, k, k <= 24 ? k : k / 4) + 1e-6); }
  at(T: number) { let a = 0, b = this.T.length; while (a < b) { const m = (a + b) >> 1; if (this.T[m] <= T) a = m + 1; else b = m; } return a - 1; }
}
export const NAMES = ['v1', 'v4', 'v24', 'v120', 'v480', 'used', 'atoday', 'y1', 'news', 'fri', 'wkend', 'a1', 'a4', 'a24', 'b1', 'b4', 'b24'];
export function feats(H: Hours, i: number, rel: Hours[], news: number): number[] { const T = H.T[i], adr = H.adr[i], wd = (Math.floor(T / 1440) + 3) % 7, out = [H.v(i, 1), H.v(i, 4), H.v(i, 24), H.v(i, 120), H.v(i, 480), Math.min(4, (H.hs[i] - H.ls[i]) / adr), Math.min(4, Math.abs(H.c[i] - H.op[i]) / adr), Math.log(H.past[i] + 1e-6), Math.min(3, news), +(wd === 4), +(wd >= 5)];
  for (const R of rel) { const j = R.at(T); if (j < 60 || T - R.T[j] > 180) { out.push(NaN, NaN, NaN); continue; } const b = Math.log(R.mean(j, 120, 60) + 1e-6); for (const k of [1, 4, 24]) out.push(Math.log(R.mean(j, k, k) + 1e-6) - b); } return out; }
export const usable = (x: number[]) => x.slice(0, 11).every(v => v === v && Math.abs(v) < 1e9);
export function width(m: Model, x: number[]) { let s = 0; for (const t of m.trees) { let k = t.f.length ? 0 : -1; while (k >= 0) { const v = x[t.f[k]]; k = (v !== v ? false : v <= t.x[k]) ? t.l[k] : t.r[k]; } s += t.v[-k - 1]; } return Math.exp(s); }
/* reach and side: 101 steps (0% to 100%) of "how far it went, in forecasts", from forecasts made before the hour. both sides together, and one side alone */
export const quant = (q: number[], p: number) => { const i = Math.min(99, Math.floor(p * 100)), f = p * 100 - i; return q[i] + (q[i + 1] - q[i]) * f; };
export const touch = (q: number[], e: number) => { if (!(e > 0)) return 1; if (e >= q[100]) return 0; let i = 0; while (i < 100 && q[i + 1] <= e) i++; const w = q[i + 1] - q[i]; return Math.max(0, 1 - (i + (w > 0 ? (e - q[i]) / w : 0)) / 100); };
