"""E254 oil and gas after a big stock-report surprise (plan edges/plans/E254_oil_gas_reports.md).
Usage: python -m edges.lead.e254_oil_gas_reports <Forex Factory csv> <Yahoo json dir: USO UNG CLF NGF BNO UGA>"""
import json
import sys
from pathlib import Path

import numpy as np
import pandas as pd

from edges.lib import bt

PLAN = "c0110b37e593a5f0e1157660eb3d537c"
COST = {"oil": .0006, "gas": .0025}
FIN = .065 / 365
CUT = pd.Timestamp("2020-01-01")
EVENT = {"oil": "Crude Oil Inventories", "gas": "Natural Gas Storage"}


def prices(z, k):
    """adjusted open and close by New York date"""
    r = json.loads((Path(z) / f"{k}.json").read_text())["chart"]["result"][0]; q = r["indicators"]["quote"][0]
    i = pd.DatetimeIndex(pd.to_datetime(r["timestamp"], unit="s", utc=True).tz_convert("America/New_York").strftime("%Y-%m-%d").tolist())
    x = pd.DataFrame(dict(o=q["open"], c=q["close"], a=r["indicators"]["adjclose"][0]["adjclose"]), index=i).dropna()
    x = x[~x.index.duplicated()]; x["o"] *= x.a / x.c; x["c"] = x.a
    return x[["o", "c"]]


def reports(csv):
    x = pd.read_csv(csv, low_memory=False); out = {}
    for k, e in EVENT.items():
        g = x[x.Event == e].copy(); g["day"] = pd.to_datetime(g.DateTime.str[:10]); g = g.drop_duplicates("day").sort_values("day")
        n = {c: pd.to_numeric(g[c].astype(str).str.replace("[MB]", "", regex=True), errors="coerce") for c in ("Actual", "Forecast")}
        s = (n["Actual"] - n["Forecast"]).values; g = pd.Series(s, g.day.values).dropna()
        big = g.abs() > g.abs().shift(1).rolling(52).quantile(.67)
        out[k] = pd.DataFrame(dict(s=g, big=big, bull=-np.sign(g)))
    return out


def trades(p, rep, mk, skip=()):
    """one row per big report: follow side, gross close to close and open to close, the report day's own move"""
    R = []; T = p.index
    for day, r in rep[rep.big].iterrows():
        i = T.searchsorted(day)
        if i < 1 or i + 1 >= len(T) or T[i] != day or p.c.iloc[i - 1] <= 0 or p.c.iloc[i] <= 0: continue
        if len(skip) and any(T[j] in skip for j in (i - 1, i, i + 1, i + 2) if j < len(T)): continue
        R.append(dict(day=day, mk=mk, side=r.bull, i=i, cc=p.c.iloc[i + 1] / p.c.iloc[i] - 1, oc=p.c.iloc[i + 1] / p.o.iloc[i + 1] - 1, own=p.c.iloc[i] / p.c.iloc[i - 1] - 1, days=(T[i + 1] - day).days))
    return pd.DataFrame(R)


def book(t, sign, col="cc"):
    side = sign * t.side
    return pd.DataFrame(dict(time=pd.DatetimeIndex(t.day).tz_localize("UTC"), mk=t.mk, gross=side * t[col], net=side * t[col] - t.mk.map(COST) - (FIN * t.days * (side > 0) if col == "cc" else 0)))


def s(b):
    n = len(b)
    return dict(n=n, gross=round(b.gross.mean() * 1e4, 1), bp=round(b.net.mean() * 1e4, 1), t=round(bt.tstat_weekly(b), 2), win=round(float((b.net > 0).mean()), 3), worst=round(float(b.net.min()) * 100, 1)) if n > 2 else dict(n=n)


def rolls(k, T):
    """last trading day of each front contract by the exchange's rule, on the days T"""
    out = set()
    for m in pd.date_range(T[0], T[-1], freq="MS"):
        i = T.searchsorted(m + pd.Timedelta(days=24), side="right") - 1 if k == "oil" else T.searchsorted(m)   # last session on or before the 25th / first session of the month
        j = i - (3 if k == "oil" and T[i] == m + pd.Timedelta(days=24) else 4 if k == "oil" else 3)
        if 0 <= j < len(T): out.add(T[j])
    return out


def main(csv, z):
    rep = reports(csv); P = {"oil": prices(z, "USO"), "gas": prices(z, "UNG")}
    t = pd.concat([trades(P[k], rep[k], k) for k in P], ignore_index=True); print("trades", t.groupby("mk").day.agg(["size", "min", "max"]).to_string())
    old = (t.day < CUT).values; out = {}
    own = pd.DataFrame(dict(time=pd.DatetimeIndex(t.day).tz_localize("UTC"), mk=t.mk, gross=t.side * t.own, net=t.side * t.own)); out["report_day_move_with_surprise"] = {k: s(own[t.mk == k]) for k in P}; print("report day", out["report_day_move_with_surprise"])
    # random days: same market, period and side counts
    r = np.random.default_rng(0); N = 2000; rnd = {1: np.zeros(N), -1: np.zeros(N)}
    for k in P:
        p = P[k]; T = p.index; cc = p.c.shift(-1) / p.c - 1; days = pd.Series(T, T).shift(-1).sub(pd.Series(T, T)).dt.days
        for part in (True, False):
            q = t[(t.mk == k) & (old == part)]; a = q.day.min(); b = q.day.max(); u = cc[(cc.index >= a) & (cc.index <= b)].dropna(); dd = days[u.index].values; u = u.values
            for n_ in range(N):
                j = r.choice(len(u), len(q), replace=False)
                for g in (1, -1): side = g * q.side.values; rnd[g][n_] += (side * u[j] - COST[k] - FIN * dd[j] * (side > 0)).sum()
    fut = pd.concat([trades(p := prices(z, f), rep[k], k, rolls(k, p.index)) for k, f in (("oil", "CLF"), ("gas", "NGF"))], ignore_index=True)
    oth = {f: trades(prices(z, f), rep["oil"], "oil") for f in ("BNO", "UGA")}
    for v, g in (("FOLLOW", 1), ("FADE", -1)):
        b = book(t, g); w = dict(all=s(b), to2019=s(b[old]), judged=s(b[~old]), oil=s(b[b.mk == "oil"]), gas=s(b[b.mk == "gas"]), next_open=s(book(t, g, "oc")), next_open_judged=s(book(t, g, "oc")[~old]), futures=s(book(fut, g)), futures_judged=s(book(fut, g)[(fut.day >= CUT).values]), **{f: s(book(x, g)) for f, x in oth.items()})
        w["beats_random_pct"] = round(float((rnd[g] / len(t) < b.net.mean()).mean()) * 100, 1); w["years"] = {int(y): [round(q.net.mean() * 1e4), len(q)] for y, q in b.groupby(b.time.dt.year)}
        w["smallest_edge_bp_for_t3"] = round(3 * w["all"]["bp"] / w["all"]["t"], 0) if w["all"]["t"] else None
        w["PASS"] = bool(all(w[x]["bp"] > 0 and w[x]["t"] >= 2 for x in ("to2019", "judged")) and w["all"]["t"] >= 3 and w["beats_random_pct"] > 95 and w["oil"]["bp"] > 0 and w["gas"]["bp"] > 0)
        out[v] = w; bt.log_attempt(PLAN, f"E254 {v}", "all", w); print("\n" + v, "PASS" if w["PASS"] else "FAIL"); [print("  ", a, c) for a, c in w.items()]
    (Path(__file__).parents[1] / "results" / "E254_oil_gas_reports.json").write_text(json.dumps(out, indent=1, default=float))


if __name__ == "__main__":
    main(*sys.argv[1:])
