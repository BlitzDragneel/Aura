/* The alarm's rules, with no clock, network or database, so past days can be replayed through exactly the code that runs live.
   Rules: trading-research/alarm/OMEGA_ALARM_DESIGN.md. It says that something is happening and a likely cause. It never says
   buy, sell, up or down: every such rule failed its test. t is always a minute number (UTC milliseconds / 60000). */
export type Mkt = { id: string, name: string, grp: 'crypto' | 'metals' | 'index' | 'dollar' | 'oil', cur: string[], main: boolean };
export type Ctx = { events: (t: number, cur: string[]) => string | null, forced: (id: string, t: number, down: boolean) => boolean };
const N5 = 8064, DAYMIN = 1440;                       // 28 days of 5-minute bars
export const RULE = { times: 6, share: 0.10, strong: 10, very: 20, strongShare: 0.15, left: 0.5, wait: 2, quiet: 120, minDays: 5, minWeekendDays: 4, phoneGap: 120, news: 15, yenShare: 0.6, slow: 0.8, spread: 1.25, phoneDay: 3 };
/* Friday 22:00 to Sunday 22:00 UTC: the big markets are shut, so weekends are compared with weekends */
export const weekend = (t: number) => { const m = ((t % (7 * DAYMIN)) + 7 * DAYMIN) % (7 * DAYMIN), d = (Math.floor(m / DAYMIN) + 4) % 7, h = (m % DAYMIN) / 60; return d === 6 || (d === 5 && h >= 22) || (d === 0 && h < 22); };
/* a market day starts at 5 PM in New York, summer and winter */
const nyShift = (() => { const c = new Map<number, number[]>(); return (t: number) => { const y = new Date(t * 6e4).getUTCFullYear(); let q = c.get(y); if (!q) { const sun = (m: number, n: number) => { const d = new Date(Date.UTC(y, m, 1)).getUTCDay(); return Date.UTC(y, m, 1 + ((7 - d) % 7) + 7 * (n - 1)) / 6e4; }; c.set(y, q = [sun(2, 2) + 420, sun(10, 1) + 360]); } return t >= q[0] && t < q[1] ? 240 : 300; }; })();
export const dayOf = (t: number) => Math.floor((t - 1020 - nyShift(t)) / DAYMIN) + 1;
export const dayStart = (d: number) => { const t = (d - 1) * DAYMIN + 1020; return t + nyShift(t + 300); };
const median = (a: number[]) => { a.sort((x, y) => x - y); const n = a.length; return n % 2 ? a[(n - 1) / 2] : (a[n / 2 - 1] + a[n / 2]) / 2; };
export const SIZE = ['', 'alarm', 'strong', 'very strong'];

class Book {                                          // what one market usually does
  constructor(public all: boolean) {}
  c = new Float32Array(N5).fill(NaN); r = new Float32Array(N5).fill(NaN); at = new Int32Array(N5); days = new Map<number, number[]>(); cacheU = new Map<number, number | null>(); cacheD: any = null; last5 = 0;
  bar(t5: number, h: number, l: number, c: number) { const i = t5 % N5, j = (t5 - 1) % N5, k = (t5 + 1) % N5; if (!(c > 0) || !(h >= l) || !(l > 0)) return; this.c[i] = c; this.at[i] = t5; this.r[i] = this.at[j] === t5 - 1 ? Math.abs(c / this.c[j] - 1) : NaN;
    if (this.at[k] === t5 + 1) this.r[k] = Math.abs(this.c[k] / c - 1); const d = dayOf(t5 * 5), q = this.days.get(d); if (!q) { this.days.set(d, [h, l, 1, c]); if (this.days.size > 45) this.days.delete(Math.min(...this.days.keys())); } else { if (h > q[0]) q[0] = h; if (l < q[1]) q[1] = l; q[2]++; q[3] = c; } if (t5 > this.last5) this.last5 = t5; this.cacheD = null; }
  close(t5: number) { const i = ((t5 % N5) + N5) % N5; return this.at[i] === t5 ? this.c[i] : NaN; }
  /* median 5-minute move within 30 minutes of this clock time, last 20 weekdays (or 8 weekend days) */
  usual(t: number): number | null { const slot = Math.floor(t / 30); if (this.cacheU.has(slot)) return this.cacheU.get(slot)!; const wk = weekend(slot * 30 + 15), v: number[] = []; let n = 0;
    for (let d = 1; d <= 27 && n < (wk ? 8 : 20); d++) { const b = slot * 30 - d * DAYMIN; if (weekend(b + 15) !== wk) continue; let got = 0; for (let m = b - 15; m < b + 45; m += 5) { const t5 = Math.floor(m / 5), i = ((t5 % N5) + N5) % N5; if (this.at[i] === t5 && this.r[i] === this.r[i]) { v.push(this.r[i]); got++; } } if (got >= 6) n++; }
    const u = n >= (wk ? RULE.minWeekendDays : RULE.minDays) ? Math.max(3e-5, median(v)) : null; if (this.cacheU.size > 60) this.cacheU.clear(); if (u != null) this.cacheU.set(slot, u); return u; }
  /* average high to low of the last 20 days, as a share of the price. coins trade all week, the others count weekdays */
  day(t: number): number | null { const d0 = dayOf(t); if (this.cacheD && this.cacheD[0] === d0) return this.cacheD[1]; let s = 0, n = 0; for (let d = d0 - 1; d > d0 - 40 && n < 20; d--) { const q = this.days.get(d); if (!q || q[2] < 200 || (!this.all && weekend(dayStart(d) + 720))) continue; s += (q[0] - q[1]) / q[3]; n++; }
    const v = n >= RULE.minDays ? s / n : null; this.cacheD = [d0, v]; return v; }
  /* high to low over the 4 hours after t, against the same clock time on earlier days of the same kind */
  usual4h(t: number): number | null { const a = Math.ceil(t / 5), wk = weekend(t), v: number[] = []; for (let d = 1; d <= 27 && v.length < 20; d++) { const b = a - d * 288; if (weekend(b * 5) !== wk) continue; let h = 0, l = 1e18, n = 0; for (let k = 0; k < 48; k++) { const c = this.close(b + k); if (c > 0) { n++; if (c > h) h = c; if (c < l) l = c; } } if (n >= 40) v.push((h - l) / l); } return v.length >= 4 ? v.reduce((x, y) => x + y, 0) / v.length : null; }
}
export class Alarm {
  mk = new Map<string, Mkt>(); book = new Map<string, Book>(); px = new Map<string, Float64Array>(); pend = new Map<string, any>(); quiet = new Map<string, any>(); fired: any[] = []; slowDone = new Map<string, number>(); slowPend = new Map<string, number>(); seen = new Map<string, number>();
  constructor(public list: Mkt[], public ctx: Ctx) { for (const m of list) { this.mk.set(m.id, m); this.book.set(m.id, new Book(m.grp === 'crypto')); } }
  /* prices are kept per source, so a move is never measured from one exchange's price to another's */
  put(src: string, id: string, t: number, p: number) { if (!(p > 0)) return; const k = src + '|' + id; let a = this.px.get(k); if (!a) this.px.set(k, a = new Float64Array(64)); const i = (t % 32) * 2; a[i] = t; a[i + 1] = p; this.seen.set(id, Math.max(t, this.seen.get(id) || 0)); }
  get(src: string, id: string, t: number) { const a = this.px.get(src + '|' + id); if (!a) return NaN; const i = (t % 32) * 2; return a[i] === t ? a[i + 1] : NaN; }
  price(id: string, t: number, srcs: string[]) { for (const s of srcs) { const p = this.get(s, id, t); if (p > 0) return p; } return NaN; }
  measure(id: string, t: number, srcs: string[]) { const b = this.book.get(id)!, u = b.usual(t), d = b.day(t); if (u == null || d == null) return null; for (const s of srcs) { let a = this.get(s, id, t - 5); const p = this.get(s, id, t); if (a > 0 && p > 0) { const near = median([a, this.get(s, id, t - 4), this.get(s, id, t - 6)].filter(x => x > 0)); if ((p / near - 1) / (p / a - 1) < 0.5) a = near; /* the price five minutes ago was the odd one out: the way back from a false price is no jolt */ const mv = p / a - 1; return { src: s, base: a, p, mv, z: Math.abs(mv) / u, sh: Math.abs(mv) / d, u, d }; } } return null; }
  ready(id: string, t: number) { const b = this.book.get(id)!; return b.usual(t) != null && b.day(t) != null; }
  size(z: number, sh: number) { return z >= RULE.very && sh >= RULE.strongShare ? 3 : z >= RULE.strong && sh >= RULE.strongShare ? 2 : z >= RULE.times && sh >= RULE.share ? 1 : 0; }
  /* one minute. returns the alarms that sound now: a jolt seen two minutes ago of which at least half is still there */
  step(t: number, srcs: string[], ids?: string[]): any[] { const out: any[] = [], now = ids || [...this.mk.keys()];
    for (const id of now) { const m = this.measure(id, t, srcs), p = this.pend.get(id);
      if (m) { const s = this.size(m.z, m.sh);
        if (p) { if (Math.sign(m.mv) === p.dir) { p.z = Math.max(p.z, m.z); p.sh = Math.max(p.sh, m.sh); if (Math.abs(m.mv) > Math.abs(p.mv)) p.mv = m.mv; } }
        else if (s) { const q = this.quiet.get(id); if (!q || t >= q.until || Math.abs(m.mv) >= 2 * q.mv || s > q.s) { this.pend.set(id, { id, t0: t, dir: Math.sign(m.mv), base: m.base, src: m.src, mv: m.mv, mv0: m.mv, z: m.z, sh: m.sh }); this.fired.push({ id, t, z: m.z, dir: Math.sign(m.mv), mv: m.mv, sh: m.sh }); } } }
      if (!p || t < p.t0 + RULE.wait) continue;
      const pn = this.get(p.src, id, t); if (!(pn > 0)) { if (t > p.t0 + 5) { this.pend.delete(id); out.push({ id, t, lost: true }); } continue; }
      this.pend.delete(id); if ((pn / p.base - 1) / p.mv0 < RULE.left) continue;      // it came straight back: a bad print, or nothing
      const s = this.size(p.z, p.sh); this.quiet.set(id, { until: t + RULE.quiet, mv: Math.abs(p.mv), s }); out.push({ id, t, t0: p.t0, s, z: p.z, sh: p.sh, mv: p.mv, dir: p.dir, p: pn, src: p.src }); }
    this.fired = this.fired.filter(f => f.t > t - 10); for (const a of out) if (!a.lost) this.cause(a, now); return out; }
  cause(a: any, ids: string[]) { const m = this.mk.get(a.id)!, near = this.fired.filter(f => Math.abs(f.t - a.t0) <= 2), G = ['crypto', 'metals', 'index', 'dollar'], on = new Set(this.list.filter(x => G.includes(x.grp) && x.main && this.seen.get(x.id)! >= a.t0 - 3 && this.ready(x.id, a.t0)).map(x => x.grp)), hit = new Set(near.map(f => this.mk.get(f.id)!).filter(x => x.main && on.has(x.grp)).map(x => x.grp));
    a.with = [...new Set(near.map(f => f.id))]; const ev = this.ctx.events(a.t0, m.cur); if (ev) return Object.assign(a, { cause: 'scheduled', sure: 'known', ev });
    if (on.size >= 2 && hit.size >= 2 && hit.size >= on.size / 2) return Object.assign(a, { cause: 'together', sure: 'guess' });
    if (a.id === 'xyz:JPY') { const other = Math.max(0, ...['xyz:EUR', 'xyz:GBP'].flatMap(k => near.filter(f => f.id === k).map(f => f.z)), ...['xyz:EUR', 'xyz:GBP'].map(k => { const q = this.measure(k, a.t0, [a.src]); return q ? q.z : 0; })), yenUp = a.p > 10 ? a.dir < 0 : a.dir > 0; if (yenUp && a.sh >= RULE.yenShare && a.z >= 2 * other) return Object.assign(a, { cause: 'yen', sure: 'guess' }); }
    if (m.grp === 'crypto' && this.ctx.forced(a.id, a.t0, a.dir < 0)) return Object.assign(a, { cause: 'forced', sure: 'likely' });
    return Object.assign(a, { cause: 'one', sure: 'unknown' }); }
  /* a big day, whether or not one jolt made it: 0.8 of a normal day from the last 5 PM New York price, or 1.25 of it from high to low. each market once a day (section 1 of the pieces added 24 December) */
  slow(t: number, srcs: string[], ids?: string[]) { const out: any[] = []; for (const id of ids || this.mk.keys()) { const m = this.mk.get(id)!, d = dayOf(t); if (!m.main || this.slowDone.get(id) === d || (m.grp !== 'crypto' && weekend(t))) continue; const b = this.book.get(id)!, q = b.day(t), p = this.price(id, t, srcs), x = b.days.get(d); if (q == null || !(p > 0)) continue; const k = Math.floor(dayStart(d) / 5) - 1; let o = b.close(k); for (let i = 1; i <= 24 && !(o > 0); i++) o = b.close(k - i); if (!(o > 0)) { const w = b.days.get(d - 1) || b.days.get(d - 2) || b.days.get(d - 3); o = w ? w[3] : NaN; } if (!(o > 0)) continue; const mv = p / o - 1, sp = x ? (Math.max(x[0], p) - Math.min(x[1], p)) / o : 0;
      if (!(Math.abs(mv) >= RULE.slow * q || sp >= RULE.spread * q)) this.slowPend.delete(id); else if (!this.slowPend.has(id)) this.slowPend.set(id, t); else if (t >= this.slowPend.get(id)! + RULE.wait) { this.slowPend.delete(id); this.slowDone.set(id, d); out.push({ id, t, t0: t, s: 2, z: null, sh: Math.max(Math.abs(mv), sp) / q, mv, wide: Math.abs(mv) < RULE.slow * q ? sp : 0, dir: Math.sign(mv), p, cause: 'slow', sure: 'known', with: [id] }); } } return out; }
  /* the phone hears only of big days: one alert for a group of markets, three a day at most. the rest waits in the log and the daily report.
     strong jolts wake the bot and are named inside an alert that is due (section 2 of the pieces added 24 December) */
  phoneLog: { t: number, g: string }[] = []; held = 0;
  group(id: string) { return id === 'xyz:JPY' ? 'yen' : this.mk.get(id)!.grp; }
  toPhone(t: number, al: any[]) { const x = al.filter(a => a.cause === 'slow'); if (!x.length) return []; this.phoneLog = this.phoneLog.filter(p => p.t > t - 2 * DAYMIN); const d = dayOf(t), n = new Set(this.phoneLog.filter(p => dayOf(p.t) === d).map(p => p.t)).size, y = x.filter(a => !this.phoneLog.some(p => p.g === this.group(a.id) && p.t > t - RULE.phoneGap)); if (!y.length) return []; if (n >= RULE.phoneDay) { this.held++; return []; } for (const a of y) this.phoneLog.push({ t, g: this.group(a.id) }); return y.sort((a, b) => b.sh - a.sh); }
}
/* ── quiet markets and breaks: information only, never an alert (sections 3 and 4) ── */
export const REAL = [[0, 28, 'back inside the quiet range'], [0.25, 47, 'just outside it'], [0.5, 59, 'a quarter to half of its height outside'], [0.75, 73, 'half to three quarters of its height outside'], [1e9, 90, 'more than three quarters of its height outside']] as const;
export class Quiet { h = new Map<number, number[]>(); box: any = null;
  constructor(public always: boolean) { }
  bar(t60: number, h: number, l: number, c: number) { if (c > 0 && h >= l) { this.h.set(t60, [h, l, c]); if (this.h.size > 1700) this.h.delete(this.h.keys().next().value!); } }
  range(t60: number) { let h = 0, l = 1e18, n = 0; for (let k = t60 - 7; k <= t60; k++) { const q = this.h.get(k); if (q) { n++; if (q[0] > h) h = q[0]; if (q[1] < l) l = q[1]; } } return n >= 7 ? [h, l] : null; }
  /* the hour that just ended: are the last 8 hours in the lowest tenth of the last 60 days for this clock time? */
  hour(t60: number) { const me = this.range(t60), end = (t60 + 1) * 60; if (!me || (!this.always && (weekend(end) || weekend(end - 480)))) return; let less = 0, n = 0; for (let d = 1; d <= 60; d++) { if (!this.always && (weekend(end - d * DAYMIN) || weekend(end - d * DAYMIN - 480))) continue; const q = this.range(t60 - d * 24); if (!q) continue; n++; if ((q[0] - q[1]) / q[1] < (me[0] - me[1]) / me[1]) less++; } if (n < (this.always ? 45 : 32)) return;
    const quiet = less / n <= 0.1; if (this.box && this.box.brk) return; if (quiet) this.box = { hi: me[0], lo: me[1], t: end, since: this.box ? this.box.since : end }; else if (this.box && end - this.box.t > DAYMIN) this.box = null; }
  /* every 15 minutes: has it left the quiet range, and has that been settled? */
  quarter(t: number, p: number) { const b = this.box; if (!b || !(p > 0)) return; const H = b.hi - b.lo; if (!(H > 0)) { this.box = null; return; } if (!b.brk) { if (p > b.hi + 0.1 * H) b.brk = { t, up: true }; else if (p < b.lo - 0.1 * H) b.brk = { t, up: false }; return; } const out = b.brk.up ? p - b.hi : b.lo - p; b.out = out / H; if (out >= H || (b.brk.up ? p <= (b.hi + b.lo) / 2 : p >= (b.hi + b.lo) / 2) || t - b.brk.t > DAYMIN) this.box = null; }
  say(t: number): any { const b = this.box; if (!b) return null; if (!b.brk) return t - b.t < 90 ? { state: 'quiet', since: b.since } : null; if (t - b.brk.t < 60) return { state: 'broke', up: b.brk.up, at: b.brk.t }; const o = b.out ?? 0, k = REAL.find((x, i) => i === 0 ? o <= 0 : o <= x[0])!; return { state: 'odds', up: b.brk.up, at: b.brk.t, percent: k[1], where: k[2] }; }
}
