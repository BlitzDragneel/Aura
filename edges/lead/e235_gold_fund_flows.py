"""E235 gold after big flows in GLD (plan edges/plans/E235_gold_fund_flows.md). Usage: python -m edges.lead.e235_gold_fund_flows <GLD archive xlsx> <Yahoo json dir: GLD SLV GDX>"""
import json, sys
import numpy as np, pandas as pd
from edges.lead import e193_index_dip_daily as d
from edges.lead.e225_credit_against_stocks import fund, s
from edges.lead.e233_big_tech_results import cut, ok
from edges.lib import bt

PLAN = "592ba490f1b51671f6928738ddda5ae2"
V = {"IN-FOLLOW": ("in", 1), "IN-FADE": ("in", -1), "OUT-FOLLOW": ("out", -1), "OUT-FADE": ("out", 1)}; H = 10


def tonnes(p):
    x = pd.read_excel(p, sheet_name="US GLD Historical Archive"); x.columns = x.columns.str.strip(); t = pd.Series(pd.to_numeric(x["Tonnes of Gold"], errors="coerce").values, pd.to_datetime(x["Date"], format="%d-%b-%Y")); return t[t > 0]


def trades(T, C, m, side, cost):
    """m[i] = big flow known on the evening of day i; in at the close of i + 1"""
    R = []; free = 0
    for i in np.flatnonzero(m) + 1:
        if i >= free and i + H < len(C) and C[i] > 0: R.append((T[i], side * (C[i + H] / C[i] - 1), (T[i + H] - T[i]).days)); free = i + H
    t = pd.DataFrame(R, columns=["day", "gross", "days"]); t["net"] = t.gross - cost - (d.FIN * t.days if side > 0 else 0); t["time"] = t.day.dt.tz_localize("UTC"); t["p"] = cut(t.day); return t


def main(p, z):
    g = fund(z, "GLD"); w = tonnes(p); T = g.index.intersection(w.index); print("prices without tonnes", len(g) - len(T), T[0].date(), T[-1].date()); g = g[T]; f = np.log(w[T]).diff(5); q = f.shift(1).rolling(250); live = T.year >= 2006; m = {"in": ((f > q.quantile(.9)) & live).values, "out": ((f < q.quantile(.1)) & live).values}; C = g.values; r = g.pct_change()[live]; mu = [r[cut(r.index) == k].mean() for k in range(3)]; print("big days", {k: int(a.sum()) for k, a in m.items()}, "biggest 5-day change %", round(f.abs().max() * 100, 1))
    a = int(np.flatnonzero(live)[0]); rng = np.random.default_rng(0); N = 1000; hits = dict.fromkeys([*V, "any"], 0)
    for _ in range(N): o = int(rng.integers(60, len(T) - a - 60)); w = [ok(trades(T[a:], C[a:], np.roll(m[k][a:], o), side, .0005)) for k, side in V.values()]; [hits.__setitem__(v, hits[v] + x) for v, x in zip(V, w)]; hits["any"] += any(w)
    out = dict(luck=hits); print(hits); other = [fund(z, k).reindex(T).values for k in ("SLV", "GDX")]
    for v, (k, side) in V.items():
        t = trades(T, C, m[k], side, .0005); e = pd.concat([trades(T, c, m[k], side, .001) for c in other]).groupby("day")[["gross", "net", "days"]].mean().reset_index(); e["time"] = e.day.dt.tz_localize("UTC")
        o = dict(all=s(t), **{f"p{j}": s(t[t.p == j]) for j in range(3)}, excess=s(t.assign(net=[x - side * H * mu[j] for x, j in zip(t.net, t.p)])), silver_miners=s(e)); o["PASS"] = bool(ok(t) and o["excess"]["t"] >= 2 and hits["any"] / N < .05 and o["silver_miners"]["t"] >= 2)
        out[v] = o; bt.log_attempt(PLAN, f"E235 {v}", "all", o); print(v, "PASS" if o["PASS"] else "FAIL"); [print("   ", x, {k: round(y, 2) for k, y in c.items()}) for x, c in o.items() if x != "PASS"]
    (d.ROOT / "results" / "E235_gold_fund_flows.json").write_text(json.dumps(out, indent=1, default=float))


if __name__ == "__main__":
    main(*sys.argv[1:])
