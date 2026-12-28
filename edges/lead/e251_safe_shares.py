"""E251 money hiding in safe shares (plan edges/plans/E251_safe_shares.md). Usage: python -m edges.lead.e251_safe_shares <E193 dir> <E197 dir> <Yahoo json dir: XLU SPY>"""
import json, sys
from pathlib import Path
import numpy as np, pandas as pd
from edges.lead import e193_index_dip_daily as d
from edges.lead.e225_credit_against_stocks import fund, index, s
from edges.lead.e226_chips_lead_nas100 import END, book, cut, finish, ok
from edges.lib import bt

PLAN = "29740f7ec5d79a5d62108ba01a0186f4"
V = {"HIDING-SHORT": ("hi", -1), "HIDING-BUY": ("hi", 1), "BOLD-BUY": ("lo", 1), "BOLD-SHORT": ("lo", -1)}; H = 20


def main(z, z7, y):
    u, m = fund(y, "XLU"), fund(y, "SPY"); D = u.index.intersection(m.index); k = (u[D].pct_change(20) - m[D].pct_change(20)).dropna(); q = k.shift(1).rolling(250); S = {"hi": k > q.quantile(.9), "lo": k < q.quantile(.1)}; X = {}; print("gap", len(k), k.index[0].date(), k.index[-1].date())
    for n, c in (("NAS100", index(z, "NDX")), ("US30", index(z, "DJI"))): c = c[(c.index >= k.index[250]) & (c.index < END)]; X[n] = (c.index, c.values, {a: m.reindex(c.index, fill_value=False).values for a, m in S.items()})
    print({n: {a: int(m.sum()) for a, m in x[2].items()} for n, x in X.items()})
    def run(o=0): return {v: pd.concat([book(T, C, np.roll(a[m], o), e, H).assign(m=n) for n, (T, C, a) in X.items()]).sort_values("time", ignore_index=True) for v, (m, e) in V.items()}
    t = run(); g = np.random.default_rng(0); N = 1000; hits = dict.fromkeys([*V, "any"], 0); L = len(X["NAS100"][0])
    for _ in range(N): r = run(int(g.integers(60, L - 60))); w = [v for v in V if ok(r[v])]; hits["any"] += bool(w); [hits.__setitem__(v, hits[v] + 1) for v in w]
    out = dict(luck=hits); print(hits); mu = {n: [x[cut(x.index) == p].mean() for p in range(3)] for n, x in ((n, pd.Series(C, T).pct_change()) for n, (T, C, _) in X.items())}; F = {i: index(z, i) for i in ("GDAXI", "N225", "FTSE", "AXJO", "GSPTSE", "HSI")} | {f.stem: index(z7, f.stem) for f in sorted(Path(z7).glob("*.csv"))}; assert len(F) == 16
    for v, (_, e) in V.items():
        q = t[v]; late = lambda x: x[x.p > 0]; R = []; days = pd.DatetimeIndex(q.day[q.m == "US30"])
        for f in F.values(): f = f[f.index < END]; D = days[days >= f.index[0]]; j = f.index.searchsorted(D, side="right"); a = j + H < len(f); i = j[a]; R.append(pd.DataFrame(dict(day=D[a], gross=e * (f.values[i + H] / f.values[i] - 1), days=(f.index[i + H] - f.index[i]).days)))
        b = finish(pd.concat(R).groupby("day").mean().reset_index(), e, .0006); o = dict(all=s(q), **{f"p{p}": s(q[q.p == p]) for p in range(3)}, since2005=s(late(q)), excess2005=s(late(q.assign(net=[a - e * H * mu[n][p] for a, n, p in zip(q.net, q.m, q.p)]))), foreign=s(b), NAS100=s(q[q.m == "NAS100"]), US30=s(q[q.m == "US30"])); o["PASS"] = bool(ok(q) and o["excess2005"]["t"] >= 2 and hits["any"] / N < .05 and o["foreign"]["t"] >= 2)
        out[v] = o; bt.log_attempt(PLAN, f"E251 {v}", "all", o); print(v, "PASS" if o["PASS"] else "FAIL"); [print("   ", a, {i: round(u, 2) for i, u in x.items()}) for a, x in o.items() if a != "PASS"]
    (d.ROOT / "results" / "E251_safe_shares.json").write_text(json.dumps(out, indent=1, default=float))


if __name__ == "__main__":
    main(*sys.argv[1:])
