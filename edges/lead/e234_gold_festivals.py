"""E234 gold around Lunar New Year and Diwali (plan edges/plans/E234_gold_festivals.md). Usage: python -m edges.lead.e234_gold_festivals <Yahoo json dir: GLD SLV>"""
import json, sys
import numpy as np, pandas as pd
from edges.lead import e193_index_dip_daily as d
from edges.lead.e225_credit_against_stocks import fund, s
from edges.lead.e233_big_tech_results import cut, ok
from edges.lib import bt

PLAN = "3316030a2c5d229811c79c9fdd4aeac7"
V = {"BEFORE": (1, -16, -1), "AFTER": (-1, -1, 9)}


def trades(c, days, v, cost, move=0):
    side, a, b = V[v]; T, C = c.index, c.values; n = T.searchsorted(pd.DatetimeIndex(days)) + move; k = (n + a >= 0) & (n + b < len(C)); n = n[k]
    t = pd.DataFrame(dict(day=T[n + a], gross=side * (C[n + b] / C[n + a] - 1), days=(T[n + b] - T[n + a]).days, f=np.array(["Lunar", "Diwali"])[(pd.DatetimeIndex(days).month >= 9)[k].astype(int)])); t["net"] = t.gross - cost - (d.FIN * t.days if side > 0 else 0); t["time"] = t.day.dt.tz_localize("UTC"); t["p"] = cut(t.day); return t.sort_values("time", ignore_index=True)


def main(z):
    D = json.load(open(d.ROOT / "results" / "E234_festival_dates.json")); days = sorted(D["lunar"] + D["diwali"]); g, sl = fund(z, "GLD"), fund(z, "SLV"); r = g.pct_change(); mu = [r[cut(r.index) == p].mean() for p in range(3)]; rng = np.random.default_rng(0); N = 1000; hits = dict(BEFORE=0, AFTER=0, any=0)
    for _ in range(N): m = rng.integers(20, 121, len(days)); w = [ok(trades(g, days, v, .0005, m)) for v in V]; hits["BEFORE"] += w[0]; hits["AFTER"] += w[1]; hits["any"] += any(w)
    out = dict(luck=hits); print(hits)
    for v, (side, a, b) in V.items():
        t = trades(g, days, v, .0005); o = dict(all=s(t), **{f"p{p}": s(t[t.p == p]) for p in range(3)}, excess=s(t.assign(net=[x - side * (b - a) * mu[p] for x, p in zip(t.net, t.p)])), silver=s(trades(sl, days, v, .001)), lunar=s(t[t.f == "Lunar"]), diwali=s(t[t.f == "Diwali"])); o["PASS"] = bool(ok(t) and o["excess"]["t"] >= 2 and hits["any"] / N < .05 and o["silver"]["t"] >= 2)
        out[v] = o; bt.log_attempt(PLAN, f"E234 {v}", "all", o); print(v, "PASS" if o["PASS"] else "FAIL"); [print("   ", x, {k: round(q, 2) for k, q in c.items()}) for x, c in o.items() if x != "PASS"]
    (d.ROOT / "results" / "E234_gold_festivals.json").write_text(json.dumps(out, indent=1, default=float))


if __name__ == "__main__":
    main(*sys.argv[1:])
