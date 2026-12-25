"""E217 gold and Bitcoin around Fed decisions (plan edges/plans/E217_fed_gold_btc.md). Usage: python -m edges.lead.e217_fed_gold_btc <E193 dir> <E200 dir>"""
import json, sys
from pathlib import Path
import numpy as np, pandas as pd
from edges.lead import e193_index_dip_daily as d
from edges.lead.e207_btc_after_nas import coin
from edges.lib import bt

PLAN = "4e65d4a61837f4ecc5eded8edf6ab526"
V = {"GP": ("G", 0), "GR": ("G", 1), "BP": ("B", -1), "BD": ("B", 0), "BA": ("B", 1)}; Y = {"G": [2011, 2019], "B": [2019, 2023]}


def table(c, cost, fin, cuts):
    g = c.pct_change().values; days = np.r_[0, np.diff(c.index.values).astype("timedelta64[D]").astype(int)]; t = pd.DataFrame(dict(time=c.index, gross=g, days=days, net=g - cost - fin / 365 * days, year=c.index.year)); t["p"] = np.digitize(t.year, cuts); t["ex"] = t.gross - t.groupby("p").gross.transform("mean"); return t.iloc[1:].reset_index(drop=True)


def flag(t, D, k): i = np.flatnonzero(t.time.isin(D)) + k; f = np.zeros(len(t), bool); f[i[(i >= 0) & (i < len(t))]] = True; return f


def bar(t): return all((t.p == k).sum() > 4 and t.net[t.p == k].mean() > 0 for k in range(3)) and bt.tstat_weekly(t) >= 3 and bt.tstat_weekly(t[t.p == 2]) >= 2


def main(z, zc):
    D = pd.read_csv(d.ROOT / "data" / "fomc_dates.csv", parse_dates=["date"]).date.dt.tz_localize("UTC"); s = lambda k: (lambda c: c[(c.index >= "2001-01-01") & (c.index < "2026-12-24")])(d.load(z, k).c)
    T = {"G": table(s("GCF"), .0004, .065, Y["G"]), "B": table(coin(zc, "BTC"), .0014, .11, Y["B"])}; S = {"G": [table(s("SIF"), .001, .065, Y["G"])], "B": [table(coin(zc, f.stem[:-4]), .0014, .11, Y["B"]) for f in sorted(Path(zc).glob("*-USD.csv")) if f.stem != "BTC-USD"]}
    F = {v: flag(T[m], D, k) for v, (m, k) in V.items()}; g = np.random.default_rng(0); hits = dict.fromkeys([*V, "any"], 0); n = 1000; print({v: int(f.sum()) for v, f in F.items()}, "Fed days missing in gold", int((~D[(D > "2001-01-02") & (D < "2026-12-24")].isin(T["G"].time)).sum()))
    for _ in range(n):
        u = g.random(); w = [v for v, (m, _) in V.items() if bar(T[m][np.roll(F[v], 5 + int(u * (len(T[m]) - 10)))])]
        for v in w: hits[v] += 1
        hits["any"] += bool(w)
    out = dict(luck=hits); print(hits)
    for v, (m, k) in V.items():
        t = T[m][F[v]]; q = pd.concat([x[flag(x, D, k)] for x in S[m]]).groupby("time")[["net", "gross", "days", "year"]].mean().reset_index(); o = dict(all=d.st(t), **{f"p{i}": d.st(t[t.p == i]) for i in range(3)}, excess=d.st(t.assign(net=t.ex)), second=d.st(q), second_last=d.st(q[q.year >= Y[m][1]]))
        o["PASS"] = bool(bar(t) and o["excess"]["t"] >= 2 and hits["any"] / n < .05 and o["second"]["t"] >= 2); out[v] = o; bt.log_attempt(PLAN, f"E217 {v}", "all", o); print(v, "PASS" if o["PASS"] else "FAIL"); [print("   ", a, {x: float(y) for x, y in b.items() if x in ("n", "bp", "t", "win", "gross", "worst")}) for a, b in o.items() if a != "PASS"]
    (d.ROOT / "results" / "E217_fed_gold_btc.json").write_text(json.dumps(out, indent=1, default=float))


if __name__ == "__main__":
    main(*sys.argv[1:])
