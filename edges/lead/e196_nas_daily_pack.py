"""E196 seven published daily rules (plan edges/plans/E196_nas_daily_pack.md). Usage: python -m edges.lead.e196_nas_daily_pack <daily csv dir>"""
import json, sys
import numpy as np, pandas as pd
from edges.lead import e193_index_dip_daily as d
from edges.lib import bt

PLAN = "9e70d9c9423bee0d6ffe0582283adab9"
RULES = ["R1", "R2", "R3", "R4", "R5", "R6", "R7"]
US = {"NAS100", "US30", "S&P500", "Russell"}


def rules(x, vix, us=True):
    """rule -> (entry mask, exit mask, most bars held), all known at the close"""
    v = vix.reindex(x.index.union(vix.index)).ffill(); v = v.reindex(x.index) if us else v.shift(1).reindex(x.index)
    c, up, ok = x.c, x.c > x.s200, x.s200.notna(); r = c.pct_change(); m5 = c > x.s5; T = x.index
    st = (v >= 1.05 * v.rolling(10).mean()); wd = pd.Series(T.weekday, index=T)
    mon = pd.Series(T.year * 12 + T.month, index=T); pos = mon.groupby(mon).cumcount(); left = mon.groupby(mon).cumcount(ascending=False)
    return {"R1": (ok & up & (c <= c.rolling(7).min()), c >= c.rolling(7).max(), 20), "R2": (ok & up & st & st.shift(1, fill_value=False) & st.shift(2, fill_value=False), x.rsi > 65, 10),
            "R3": (ok & (v > v.rolling(20).mean() + 2 * v.rolling(20).std()), v < v.rolling(10).mean(), 10), "R4": (ok & ~up & x.d3, m5, 10),
            "R5": (ok & (left == 4) & (mon != mon.iloc[-1]), pos == 2, 12), "R6": (ok & (r <= -2 * r.shift().rolling(20).std()), m5, 10), "R7": (ok & (wd == 0) & (wd.shift() == 4) & (r < 0) & (r.shift() < 0), m5, 10)}


def run(x, r, late=0, stop=0.):
    m, ex, mx = r; m, ex = m.values, ex.values; T = x.index; C, O, L, A = (x[k].values for k in ("c", "o", "l", "atr")); up = (x.c > x.s200).values; out = []; free = 0
    for i in np.flatnonzero(m):
        e = i + late
        if e < free or e + 1 >= len(C): continue
        px = None
        for k in range(e + 1, min(e + mx + 1, len(C))):
            if stop and L[k] <= C[e] - stop * A[i]: px = min(O[k], C[e] - stop * A[i]); break
            if ex[k]: break
        px = C[k] if px is None else px; out.append((T[e], px / C[e] - 1, k - e, (T[k] - T[e]).days, up[e])); free = k
    t = pd.DataFrame(out, columns=["time", "gross", "bars", "days", "up"]); t["net"] = t.gross - d.COST - d.FIN * t.days; t["year"] = t.time.dt.year; return t


def excess(x, t):
    ret = x.c.pct_change().shift(-1); cut = lambda y: np.digitize(y, [2005, 2016]); p, up = cut(x.index.year), (x.c > x.s200).values; ok = x.s200.notna().values
    mu = {(k, u): ret[(p == k) & (up == u) & ok].mean() for k in range(3) for u in (False, True)}; t = t.copy(); t["net"] = [g - mu[(k, bool(u))] * b for g, k, u, b in zip(t.gross, cut(t.year), t.up, t.bars)]; return t


P = lambda t: dict(disc=d.st(t[t.year <= 2004]), val=d.st(t[(t.year > 2004) & (t.year <= 2015)]), final=d.st(t[t.year > 2015]))


def bar(t):
    q = [t[t.year <= 2004], t[(t.year > 2004) & (t.year <= 2015)], t[t.year > 2015]]
    return all(len(a) > 10 and a.net.mean() > 0 for a in q) and all(bt.tstat_weekly(a) >= 2 for a in q[1:])


def main(z):
    X = {n: d.load(z, k) for n, k in {**d.MAIN, **d.UNSEEN, **d.INFO}.items()}; vix = d.load(z, "VIX").c; R = {n: rules(x, vix, n in US) for n, x in X.items()}; N = X["NAS100"]; out = {}
    g = np.random.default_rng(0); hits = dict.fromkeys(RULES + ["any"], 0); n = 300
    for _ in range(n):
        k = int(g.integers(60, len(N) - 60)); w = [r for r in RULES if bar(run(N, (*(pd.Series(np.roll(q.fillna(False).values.astype(bool), k)) for q in R["NAS100"][r][:2]), R["NAS100"][r][2])))]
        for r in w: hits[r] += 1
        hits["any"] += bool(w)
    out["luck"] = dict(draws=n, hits=hits); print("luck", hits)
    d3 = d.run(N, d.rules(N)["D3"]); held = set(); ix = N.index
    for _, t in d3.iterrows(): i = ix.get_loc(t.time); held |= set(ix[i:i + int(t.bars)])
    for r in RULES:
        T = {m: run(x, R[m][r]) for m, x in X.items()}; t = T["NAS100"]; ex = excess(N, t); u = pd.concat([T[m][T[m].year > 2004] for m in d.UNSEEN]); ue = pd.concat([excess(X[m], T[m]) for m in d.UNSEEN]); f = t[t.year > 2004]
        o = dict(nas=P(t), excess_2005on=d.st(ex[ex.year > 2004]), stop3=P(run(N, R["NAS100"][r], stop=3.)), late=P(run(N, R["NAS100"][r], late=1)), unseen=d.st(u), unseen_excess=d.st(ue[ue.year > 2004]),
                 unseen_each={m: [int((T[m].year > 2004).sum()), round(T[m][T[m].year > 2004].net.mean() * 1e4, 1)] for m in d.UNSEEN}, us30=P(T["US30"]), gold=P(T["Gold"]), silver=P(T["Silver"]), below200_2005on=d.st(f[~f.up]),
                 outside_D3=d.st(f[~f.time.isin(held)]), per_year=round(len(f) / 22, 1), years_up=[int((f.groupby("year").net.sum() > 0).sum()), int(f.year.nunique())], worst_run_pct=round((f.net.cumsum() - f.net.cumsum().cummax()).min() * 100, 1))
        o["PASS"] = bool(bar(t) and o["excess_2005on"]["t"] >= 2 and o["unseen"]["t"] >= 2 and sum(v[1] > 0 for v in o["unseen_each"].values()) >= 6 and hits["any"] / n < .05)
        out[r] = o; bt.log_attempt(PLAN, f"E196 {r}", "all", o); print(r, "PASS" if o["PASS"] else "FAIL"); [print("   ", k, json.dumps(v, default=float)) for k, v in o.items() if k not in ("PASS", "gold", "silver")]
    out["now"] = {m: {r: str(R[m][r][0][lambda s: s].index[-1].date()) for r in RULES} for m in ("NAS100",)}; print(out["now"])
    (d.ROOT / "results" / "E196_nas_daily_pack.json").write_text(json.dumps(out, indent=1, default=float))


if __name__ == "__main__":
    main(sys.argv[1])
