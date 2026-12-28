"""E252 the winter half-year (plan edges/plans/E252_winter_half.md). Usage: python -m edges.lead.e252_winter_half <E193 dir> <E197 dir>"""
import json, sys
from pathlib import Path
import numpy as np, pandas as pd
from edges.lead import e193_index_dip_daily as d
from edges.lead.e225_credit_against_stocks import index, s
from edges.lead.e226_chips_lead_nas100 import END, cut, ok
from edges.lib import bt

PLAN = "42fdf3672ef6ad2adec12c080a7e8b3b"
V = {"WINTER-BUY": (10, 1), "SUMMER-SHORT": (4, -1)}


def halves(c, month, e, cost, shift=0):
    """entry at the last close of `month`, exit at the last close six months on; shift moves every date by that many sessions, round the end"""
    T, C = c.index, c.values; L = len(c); last = pd.Series(range(L), T).groupby([T.year, T.month]).max(); R = []
    for (y, m), i in last.items():
        q = (y + (m + 6 > 12), (m + 6 - 1) % 12 + 1)
        if m != month or q not in last.index or (y, m) == (T[-1].year, T[-1].month) or q == (T[-1].year, T[-1].month): continue
        a, b = (i + shift) % L, (last[q] + shift) % L
        if a < b: R.append((T[a], T[b], e * (C[b] / C[a] - 1), (T[b] - T[a]).days, b - a))
    t = pd.DataFrame(R, columns=["day", "out", "gross", "days", "n"]); t["net"] = t.gross - cost - (e > 0) * d.FIN * t.days; t["time"] = pd.DatetimeIndex(t.day).tz_localize("UTC"); t["p"] = cut(t.day); return t


def main(z, z7):
    X = {n: index(z, k) for n, k in (("NAS100", "NDX"), ("US30", "DJI"))}; X = {n: c[c.index < END] for n, c in X.items()}; run = lambda v, o=0: pd.concat([halves(c, *V[v], d.COST, o).assign(m=n) for n, c in X.items()]).sort_values("time", ignore_index=True)
    g = np.random.default_rng(0); N = 1000; hits = dict.fromkeys([*V, "any"], 0)
    for _ in range(N): o = int(g.integers(20, 8000)); w = [v for v in V if ok(run(v, o))]; hits["any"] += bool(w); [hits.__setitem__(v, hits[v] + 1) for v in w]
    out = dict(luck=hits); print({n: (str(c.index[0].date()), str(c.index[-1].date())) for n, c in X.items()}, hits); mu = {n: [r[cut(r.index) == p].mean() for p in range(3)] for n, r in ((n, c.pct_change()) for n, c in X.items())}; F = {i: index(z, i) for i in ("GDAXI", "N225", "FTSE", "AXJO", "GSPTSE", "HSI")} | {f.stem: index(z7, f.stem) for f in sorted(Path(z7).glob("*.csv"))}; assert len(F) == 16
    for v, (m, e) in V.items():
        q = run(v); late = lambda x: x[x.p > 0]; b = pd.concat([halves(c[c.index < END], m, e, .0006) for c in F.values()]); b = b.assign(day=pd.DatetimeIndex(b.day).to_period("M").to_timestamp()).groupby("day")[["gross", "net", "days"]].mean().reset_index(); b["time"] = pd.DatetimeIndex(b.day).tz_localize("UTC")
        o = dict(all=s(q), **{f"p{p}": s(q[q.p == p]) for p in range(3)}, since2005=s(late(q)), excess2005=s(late(q.assign(net=[a - e * k * mu[n][p] for a, k, n, p in zip(q.net, q.n, q.m, q.p)]))), foreign=s(b), NAS100=s(q[q.m == "NAS100"]), US30=s(q[q.m == "US30"])); o["PASS"] = bool(ok(q) and o["excess2005"]["t"] >= 2 and hits["any"] / N < .05 and o["foreign"]["t"] >= 2)
        out[v] = o; bt.log_attempt(PLAN, f"E252 {v}", "all", o); print(v, "PASS" if o["PASS"] else "FAIL"); [print("   ", a, {i: round(u, 2) for i, u in x.items()}) for a, x in o.items() if a != "PASS"]
    (d.ROOT / "results" / "E252_winter_half.json").write_text(json.dumps(out, indent=1, default=float))


if __name__ == "__main__":
    main(*sys.argv[1:])
