"""E209 weekly dip buying on indices (plan edges/plans/E209_weekly_dip.md). Usage: python -m edges.lead.e209_weekly_dip <E193 dir> <E197 dir>"""
import json, sys
from pathlib import Path
import numpy as np, pandas as pd
from edges.lead import e193_index_dip_daily as d
from edges.lib import bt

PLAN = "ed6ba9e9ac7a96d315117e182633de63"
V = {"A": (2, 1, 0), "B": (2, 4, 1), "C": (3, 1, 0), "D": (3, 4, 1), "E": (3, 4, 0)}         # lower closes in a row, most weeks held, leave at the first higher close


def weekly(x):
    """last close of each week, labelled by its Friday; weeks not yet over are dropped"""
    k = x.index.normalize() + pd.to_timedelta(4 - x.index.weekday, unit="D"); w = pd.DataFrame(dict(c=x.c.groupby(k).last(), t=pd.Series(x.index, x.index).groupby(k).last())); w = w[w.index < "2026-12-24"]
    w["up"] = w.c > w.c.rolling(40).mean(); w["r"] = w.c.pct_change(); w["days"] = w.t.diff().dt.days; dn = w.r < 0; w["n2"] = dn & dn.shift(fill_value=False); w["n3"] = w.n2 & dn.shift(2, fill_value=False); return w


def pos(w, v, shift=0):
    """1 while held; the return earned is the FOLLOWING week's. Returns position, new entries"""
    n, most, hi = V[v]; sig = (w.up & w[f"n{n}"]).values; r = w.r.values; sig = np.roll(sig, shift); p = np.zeros(len(w)); e = np.zeros(len(w), bool); left = 0
    for i in range(len(w)):
        if left and hi and r[i] > 0: left = 0
        if not left and sig[i]: left = most; e[i] = True
        if left: p[i] = 1; left -= 1
    return p, e


def ret(w, p, e, mu=None):
    q = np.r_[0, p[:-1]]; x = pd.Series(q * (w.r.fillna(0).values - .065 / 365 * w.days.fillna(0).values) - np.r_[0, e[:-1]] * .0003, w.index); return x if mu is None else pd.Series(q * (w.r.fillna(0).values - mu), w.index)


def nw(x, L=4):
    e = x - x.mean(); v = (e @ e + 2 * sum((1 - k / (L + 1)) * (e[k:].values @ e[:-k].values) for k in range(1, L + 1))) / len(x) ** 2; return float(x.mean() / v ** .5) if v > 0 else 0.


cut = lambda ix: np.digitize(ix.year, [2005, 2016])


def drift(w):
    y = cut(w.index); u = w.up.shift(fill_value=False).values; return np.array([w.r[(y == k) & u].mean() for k in range(3)])[y]


def bar(b):
    y = cut(b.index); return all(b[y == k].mean() > 0 for k in range(3)) and nw(b[y > 0]) >= 3 and nw(b[y == 2]) >= 2


def main(z, z7):
    W = {k: weekly(d.load(z, k)) for k in ("NDX", "DJI")}; U = {k: weekly(d.load(z, k)) for k in ("GSPC", "RUT", "GDAXI", "N225", "FTSE", "AXJO", "GSPTSE", "HSI")} | {p.stem: weekly(d.load(z7, p.stem)) for p in sorted(Path(z7).glob("*.csv"))}
    book = lambda X, v, s=0, ex=False: pd.concat([ret(w, *pos(w, v, s), drift(w) if ex else None)[w.index >= w.index[40]] for w in X.values()], axis=1).mean(axis=1)
    g = np.random.default_rng(0); hits = dict.fromkeys([*V, "any"], 0); n = 1000; S = len(W["DJI"])
    for _ in range(n):
        s = int(g.integers(20, S - 20)); h = [v for v in V if bar(book(W, v, s))]
        for v in h: hits[v] += 1
        hits["any"] += bool(h)
    out = dict(luck=hits, second=list(U)); print(hits, len(U)); D3 = {}
    for k in W: x = d.load(z, k); t = d.run(x, d.rules(x)["D3"]); a = np.zeros(len(x), bool); ix = x.index.get_indexer(t.time); [a.__setitem__(slice(i, i + b + 1), True) for i, b in zip(ix, t.bars)]; D3[k] = pd.Series(a, x.index)
    for v in V:
        b, e, u = book(W, v), book(W, v, ex=True), book(U, v); y = cut(b.index); u = u[u.index.year >= 2005]; tr = {k: pos(w, v)[1] for k, w in W.items()}; per = []
        for k, w in W.items(): x = ret(w, *pos(w, v)); a = tr[k]; per += [x.values[i + 1:i + 1 + V[v][1]] @ pos(w, v)[0][i:i + V[v][1]][:len(x) - i - 1] for i in np.flatnonzero(a)]
        o = dict(trades=len(per), bp_a_trade=round(float(np.mean(per)) * 1e4, 1), win=round(float(np.mean(np.array(per) > 0)), 2), worst=round(float(min(per)) * 100, 1), pct_a_year_since_2005=round(float(b[y > 0].mean() * 5200), 2), t_since_2005=round(nw(b[y > 0]), 2),
                 **{f"p{k}": [round(float(b[y == k].mean() * 5200), 2), round(nw(b[y == k]), 2)] for k in range(3)}, excess_t=round(nw(e[y > 0]), 2), second=[round(float(u.mean() * 5200), 2), round(nw(u), 2)], second_2016on=round(nw(u[u.index.year > 2015]), 2),
                 entries_inside_D3=round(float(np.mean(np.concatenate([D3[k].reindex(W[k].t[tr[k]]).values for k in W]))), 2))
        o["PASS"] = bool(bar(b) and o["excess_t"] >= 2 and hits["any"] / n < .05 and o["second"][1] >= 2); out[v] = o; bt.log_attempt(PLAN, f"E209 {v}", "all", o); print(v, json.dumps(o))
    (d.ROOT / "results" / "E209_weekly_dip.json").write_text(json.dumps(out, indent=1))


if __name__ == "__main__":
    main(*sys.argv[1:])
