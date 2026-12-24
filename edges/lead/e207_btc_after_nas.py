"""E207 Bitcoin after a strong or weak NAS100 close (plan edges/plans/E207_btc_after_nas.md). Usage: python -m edges.lead.e207_btc_after_nas <E193 csv dir> <E200 csv dir>"""
import json, sys
from pathlib import Path
import numpy as np, pandas as pd
from edges.lead import e193_index_dip_daily as d
from edges.lib import bt

PLAN = "0d6b1f0b21bca02ccffbfa373b424b0c"
V = {"S1": (1, 1), "S3": (1, 3), "W1": (-1, 1), "W3": (-1, 3)}; cut = lambda y: np.digitize(y, [2019, 2023])


def coin(z, k):
    x = pd.read_csv(Path(z) / f"{k}-USD.csv"); x.columns = ["t", "c", *x.columns[2:]]; s = pd.Series(x.c.values, pd.to_datetime(x.t, utc=True)); s = s[s.index < "2026-12-24"]
    assert (np.diff(s.index.values) == np.timedelta64(1, "D")).mean() > .99, k; return s


def run(c, sig, side, hold):
    C, T = c.values, c.index; out = []; free = 0
    for i in np.flatnonzero(sig):
        if i < free or i + hold >= len(C): continue
        g = side * (C[i + hold] / C[i] - 1); out.append((T[i], g, hold, g - .0014 - (.11 / 365 * hold if side > 0 else 0))); free = i + hold
    t = pd.DataFrame(out, columns=["time", "gross", "days", "net"]); t["year"] = t.time.dt.year; return t


def bar(t):
    k = cut(t.year); return all((k == p).sum() > 5 and t.net[k == p].mean() > 0 for p in range(3)) and bt.tstat_weekly(t) >= 3 and bt.tstat_weekly(t[k == 2]) >= 2


def main(z, zc):
    r = d.load(z, "NDX").c.pct_change(); q = r / r.rolling(60).std().shift(); c = coin(zc, "BTC"); A = {k: coin(zc, k) for k in ("ETH", "LTC", "XRP")}
    sig = lambda s, side: (side * q.reindex(s.index) >= 1).values
    rb = c.pct_change(); mu = np.array([rb[cut(c.index.year) == p].mean() for p in range(3)]); g = np.random.default_rng(0); hits = dict.fromkeys([*V, "any"], 0); n = 1000; G = {1: sig(c, 1), -1: sig(c, -1)}
    for _ in range(n):
        o = 7 * int(g.integers(9, len(c) // 7 - 9)); w = [k for k, (s, h) in V.items() if bar(run(c, np.roll(G[s], o), s, h))]                    # whole weeks: keeps the weekday mix
        for k in w: hits[k] += 1
        hits["any"] += bool(w)
    out = dict(luck=hits, strong=int(G[1].sum()), weak=int(G[-1].sum()), btc_bp_a_day=(mu * 1e4).round(1).tolist()); print(out)
    for k, (s, h) in V.items():
        t = run(c, G[s], s, h); y = cut(t.year); s2 = pd.concat([run(x, sig(x, s), s, h) for x in A.values()]).groupby("time")[["net", "gross", "days"]].mean().reset_index(); s2["year"] = s2.time.dt.year
        o = dict(all=d.st(t), **{f"p{p}": d.st(t[y == p]) for p in range(3)}, excess=d.st(t.assign(net=t.gross - s * h * mu[y])), second=d.st(s2), second_2023on=d.st(s2[s2.year > 2022])); o["PASS"] = bool(bar(t) and o["excess"]["t"] >= 2 and hits["any"] / n < .05 and o["second"]["t"] >= 2)
        out[k] = o; bt.log_attempt(PLAN, f"E207 {k}", "all", o); print(k, "PASS" if o["PASS"] else "FAIL"); [print("   ", a, {b: float(v) for b, v in u.items() if b in ("n", "bp", "t", "win", "gross", "worst")}) for a, u in o.items() if a != "PASS"]
    (d.ROOT / "results" / "E207_btc_after_nas.json").write_text(json.dumps(out, indent=1, default=float))


if __name__ == "__main__":
    main(*sys.argv[1:])
