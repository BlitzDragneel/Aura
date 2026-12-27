"""E233 NAS100 around big-tech results (plan edges/plans/E233_big_tech_results.md). Usage: python -m edges.lead.e233_big_tech_results <dates.json: firm -> [event date, filed, accepted]> <E193 dir>"""
import json, sys
import numpy as np, pandas as pd
from edges.lead import e193_index_dip_daily as d
from edges.lead.e225_credit_against_stocks import index, s
from edges.lib import bt

PLAN = "012688375456e0b74247ad0758e4e2b6"
cut = lambda T: np.digitize(pd.DatetimeIndex(T).year, [2012, 2019])


def seasons(D, firms):
    """(first, last) results day of each season in which at least three of the four firms reported"""
    out = []
    for y in range(2004, 2027):
        for m in (1, 4, 7, 10):
            lo, hi = f"{y}-{m:02d}-10", f"{y}-{m + 1:02d}-15"; got = [max(x) for x in ([r[0] for r in D[f] if lo <= r[0] <= hi] for f in firms) if x]
            if len(got) >= 3: out.append((min(got), max(got)))
    return out


def trades(c, ev, move=None):
    """BEFORE: 5 sessions up to the close of the first results day. AFTER: 10 sessions from the close of the session after the last"""
    T, C = c.index, c.values; R = {}
    for v, day, a, b in (("BEFORE", 0, -5, 0), ("AFTER", 1, 1, 11)):
        n = T.searchsorted(pd.DatetimeIndex([e[day] for e in ev])) + (0 if move is None else move); n = n[(n + a >= 0) & (n + b < len(C))]; t = pd.DataFrame(dict(day=T[n + a], gross=C[n + b] / C[n + a] - 1, days=(T[n + b] - T[n + a]).days)); t["net"] = t.gross - d.COST - d.FIN * t.days; t["time"] = t.day.dt.tz_localize("UTC"); t["p"] = cut(t.day); R[v] = t.sort_values("time", ignore_index=True)
    return R


def ok(t): return all((t.p == q).any() and t.net[t.p == q].mean() > 0 for q in range(3)) and bt.tstat_weekly(t) >= 3 and bt.tstat_weekly(t[t.p == 2]) >= 2


def main(f, z):
    D = json.load(open(f)); n, u = index(z, "NDX"), index(z, "DJI"); tech, bank = seasons(D, ("AAPL", "MSFT", "GOOGL", "AMZN")), seasons(D, ("JPM", "GS", "BAC", "C")); print(len(tech), "tech seasons", tech[:2], tech[-2:]); print(len(bank), "bank seasons", bank[:2], bank[-2:])
    t, b, w = trades(n, tech), trades(u, bank), trades(u, tech); g = np.random.default_rng(0); N = 1000; hits = dict(BEFORE=0, AFTER=0, any=0)
    for _ in range(N): r = {v: ok(q) for v, q in trades(n, tech, g.integers(11, 51, len(tech))).items()}; [hits.__setitem__(v, hits[v] + a) for v, a in r.items()]; hits["any"] += any(r.values())
    out = dict(luck=hits, seasons=len(tech)); print(hits); r1 = n[n.index >= "2004-10-01"].pct_change(); mu = [r1[cut(r1.index) == p].mean() for p in range(3)]
    for v, h in (("BEFORE", 5), ("AFTER", 10)):
        q = t[v]; o = dict(all=s(q), **{f"p{p}": s(q[q.p == p]) for p in range(3)}, excess=s(q.assign(net=[a - h * mu[p] for a, p in zip(q.net, q.p)])), US30_banks=s(b[v]), US30_tech_dates=s(w[v])); o["PASS"] = bool(ok(q) and o["excess"]["t"] >= 2 and hits["any"] / N < .05 and o["US30_banks"]["t"] >= 2)
        out[v] = o; bt.log_attempt(PLAN, f"E233 {v}", "all", o); print(v, "PASS" if o["PASS"] else "FAIL"); [print("   ", a, {k: round(x, 2) for k, x in c.items()}) for a, c in o.items() if a != "PASS"]
    (d.ROOT / "results" / "E233_big_tech_results.json").write_text(json.dumps(out, indent=1, default=float))


if __name__ == "__main__":
    main(*sys.argv[1:])
