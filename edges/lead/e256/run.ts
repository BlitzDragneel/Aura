// the watcher's own functions over a price file. bun run.ts <csv> <bar minutes> <out>
import { days, flat, firstBreak, follow, cost, dayOf, minOf, tradingDay, FLAT, RULE, type Bar } from './gold_core.ts';
const [f, tfs, out] = process.argv.slice(2), tf = +tfs, M = 6e4;
const B: Bar[] = (await Bun.file(f).text()).trim().split('\n').slice(1).map(l => { const x = l.split(',').map(Number); return [x[0], x[1], x[2], x[3], x[4]] as Bar; });
const D = days(B), by = new Map<number, Bar[]>(); for (const b of B) { const k = dayOf(b[0]); if (!tradingDay(k)) continue; (by.get(k) || by.set(k, []).get(k)!).push(b); }
const rows = ['k,s,t,entry,stop,out,why,N,moved,flat'];
for (const d of D) { const z = flat(D, d.k); if (!z) continue; const day = by.get(d.k)!, b = firstBreak(day.filter(x => minOf(x[0]) >= FLAT.from && minOf(x[0]) < FLAT.to), z.hi, z.lo); if (!b) continue;
  const risk = FLAT.stop * z.N, stop = b.p - b.s * risk, end = b.t + (RULE.out - minOf(b.t)) * M, L = day.filter(x => x[0] >= b.t), e = L[0]; let r: any = null;
  if (b.s > 0 ? e[3] <= stop : e[2] >= stop) r = { out: stop, why: 'stop' }; else r = follow({ s: b.s, entry: b.p, stop, best: 0, worst: 0 }, L.slice(1), end);
  if (!r) { const q = L[L.length - 1]; r = { out: q[4], why: 'close' }; }
  rows.push([d.k, b.s, b.t, b.p, stop, r.out, r.why, z.N, z.moved, +z.ok].join(',')); }
await Bun.write(out, rows.join('\n')); console.log(f, 'days', D.length, 'first breaks', rows.length - 1);
