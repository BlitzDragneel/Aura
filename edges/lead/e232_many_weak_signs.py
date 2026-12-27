"""E232 many weak signs together (plan edges/plans/E232_many_weak_signs.md). Usage: python -m edges.lead.e232_many_weak_signs <E193 dir> <E197 dir> <Yahoo json dir: SOX> <Yahoo json dir: HYG IEI>"""
import json, sys
from pathlib import Path
import numpy as np, pandas as pd
from edges.lead import e193_index_dip_daily as d
from edges.lead.e225_credit_against_stocks import fund, index, s
from edges.lib import bt

PLAN = "a2263ee678b7727937f6026db7e3d1e6"
END, H = "2026-12-24", 5; YEARS = range(2001, 2027); cut = lambda T: np.digitize(pd.DatetimeIndex(T).year, [2009, 2018])


def surprise(a, b, w):
    a, b = np.log(a).diff(w), np.log(b).diff(w); A, B = a.shift(w), b.shift(w); r = lambda x: x.rolling(250).mean(); k = (r(A * B) - r(A) * r(B)) / (r(B * B) - r(B) ** 2); return a - r(A) - k * (b - r(B))


def outside(z, sox, credit):
    n = index(z, "NDX"); v, y, u = (index(z, k).reindex(n.index).ffill(limit=5) for k in ("VIX", "TNX", "DX-Y.NYB")); ch, cr = fund(sox, "SOX"), np.exp(np.log(fund(credit, "HYG")) - np.log(fund(credit, "IEI")))
    return pd.DataFrame(dict(vix250=(v - v.rolling(250).mean()) / v.rolling(250).std(), vix10=np.log(v / v.rolling(10).mean()), yield20=y.diff(20), dollar20=np.log(u).diff(20).shift(1), chips=surprise(ch.reindex(n.index), n, 20), credit=surprise(cr.reindex(n.index), n, 5)))


class Market:
    def __init__(s, x, out, late, cost):
        x = x[x.index < END]; x.index = pd.DatetimeIndex(x.index.strftime("%Y-%m-%d").tolist()); x = x[~x.index.duplicated()]; c, T = x.c, x.index; sd = c.pct_change().rolling(60).std(); l = np.log(c)
        o = out; j = o.index.searchsorted(T, side="left" if late else "right") - 1; o = o.values[np.maximum(j, 0)]; m = T.year * 12 + T.month; g = pd.Series(1, T).groupby(m); me = (g.cumsum().values <= 2) | (g.transform("size").values - g.cumcount().values <= 5)
        s.X = np.column_stack([l.diff(1) / sd, l.diff(5) / sd / 5 ** .5, l.diff(20) / sd / 20 ** .5, c / x.s200 - 1, c / c.rolling(250).max() - 1, x.ibs, np.where(x.s200.notna(), (x.d3 & (c > x.s200)) * 1., np.nan), o, me * 1.]).astype(float)
        i = np.arange(len(c)); e = np.minimum(i + H, len(c) - 1); s.g = c.values[e] / c.values - 1; s.y = s.g / (sd.values * H ** .5); s.days = (T[e] - T).days.values; s.T, s.cost, s.live = T, cost, (i + H < len(c)) & (sd.values > 0) & x.s200.notna().values; s.Y = T.year.values
        s.ok = s.live & np.r_[s.Y[H:] == s.Y[:-H], np.zeros(H, bool)]                                 # training rows end inside their own year


def world(M):
    """for each test year: standardised signs, and the matrix that turns training targets into weights"""
    out = []; X, Y, ok = np.vstack([m.X for m in M]), np.concatenate([m.Y for m in M]), np.concatenate([m.ok for m in M])
    for y in YEARS:
        a = ok & (Y < y); mu = np.nanmean(X[a], 0); sd = np.nanstd(X[a], 0); bad = ~np.isfinite(mu) | ~(sd > 0); Z = np.nan_to_num(np.clip((X - np.where(bad, 0, mu)) / np.where(bad, 1, sd), -3, 3)); Z[:, bad] = 0; A = Z[a]; m0 = A.mean(0); A = A - m0
        out.append((a, A @ np.linalg.inv(A.T @ A + len(A) * np.eye(A.shape[1])), A, Z[Y == y] - m0, Y == y))
    return out


def play(M, W, shift=0):
    y, g, live = (np.concatenate([np.roll(getattr(m, k), shift) for m in M]) for k in ("y", "g", "live")); y = np.where(live, np.clip(np.nan_to_num(y), -5, 5), 0); side = np.zeros(len(y)); B = []
    for a, P, A, Z, q in W:
        t = y[a]; b = t @ P; B.append(b); f = A @ b + t.mean(); lo, hi = np.percentile(f, (20, 80)); p = Z @ b + t.mean(); side[q] = np.where((p > 0) & (p > hi), 1, np.where((p < 0) & (p < lo), -1, 0))
    R = {}; at = 0; side = np.where(live, side, 0)
    for v in ("BOTH", "LONG"):
        r = []; at = 0
        for k, m in enumerate(M):
            n = len(m.T); sg = side[at:at + n]; free = 0
            for i in np.flatnonzero(sg if v == "BOTH" else sg > 0):
                if i >= free: r.append((m.T[i], k, sg[i], sg[i] * g[at + i], m.days[i], m.cost)); free = i + H
            at += n
        t = pd.DataFrame(r, columns=["day", "m", "side", "gross", "days", "cost"]); t["net"] = t.gross - t.cost - np.where(t.side > 0, d.FIN * t.days, 0); t["time"] = pd.DatetimeIndex(t.day).tz_localize("UTC"); t["p"] = cut(t.day); R[v] = t.sort_values("time", ignore_index=True)
    return R, np.array(B)


def ok(t): return all((t.p == q).any() and t.net[t.p == q].mean() > 0 for q in range(3)) and bt.tstat_weekly(t[t.day >= "2005"]) >= 3 and bt.tstat_weekly(t[t.p == 2]) >= 2


def main(z, z7, sox, credit):
    o = outside(z, sox, credit); names = ["last 1", "last 5", "last 20", "from 200-day", "from high", "place in range", "three lower", *o.columns, "month end"]; A = [Market(d.load(z, k), o, False, d.COST) for k in ("NDX", "DJI")]; o2 = o.assign(credit=np.nan)
    F = [Market(d.load(p, k), o2, True, .0006) for p, k in [(z, k) for k in ("GDAXI", "N225", "FTSE", "AXJO", "GSPTSE", "HSI")] + [(z7, f.stem) for f in sorted(Path(z7).glob("*.csv"))]]; assert len(F) == 16
    W = world(A); t, B = play(A, W); f, _ = play(F, world(F)); g = np.random.default_rng(0); N = 1000; hits = dict(BOTH=0, LONG=0, any=0); n = min(len(m.T) for m in A)
    print("weights 2001 / 2014 / 2026"); [print("   ", k, np.round(B[[0, 13, 25], i], 3)) for i, k in enumerate(names)]
    for _ in range(N): r = [ok(q) for q in play(A, W, int(g.integers(260, n - 260)))[0].values()]; hits["BOTH"] += r[0]; hits["LONG"] += r[1]; hits["any"] += any(r)
    out = dict(luck=hits, weights_2026=dict(zip(names, B[-1]))); print(hits); mu = [[m.g[m.live & (cut(m.T) == p) & (m.Y >= 2001)].mean() for p in range(3)] for m in A]
    for v in t:
        q = t[v]; ex = q.assign(net=[a - s_ * mu[k][p] for a, s_, k, p in zip(q.net, q.side, q.m, q.p)]); e = f[v].groupby("day")[["net", "gross", "days"]].mean().reset_index(); e["time"] = pd.DatetimeIndex(e.day).tz_localize("UTC"); L = lambda x: x[x.day >= "2005"]
        r = dict(all=s(q), **{f"p{p}": s(q[q.p == p]) for p in range(3)}, since2005=s(L(q)), excess2005=s(L(ex)), foreign2005=s(L(e)), NAS100=s(q[q.m == 0]), US30=s(q[q.m == 1]), **({"shorts": s(q[q.side < 0])} if v == "BOTH" else {})); r["PASS"] = bool(ok(q) and r["excess2005"]["t"] >= 2 and hits["any"] / N < .05 and r["foreign2005"]["t"] >= 2)
        out[v] = r; bt.log_attempt(PLAN, f"E232 {v}", "all", r); print(v, "PASS" if r["PASS"] else "FAIL"); [print("   ", a, {k: round(x, 2) for k, x in b.items()}) for a, b in r.items() if a != "PASS"]
    (d.ROOT / "results" / "E232_many_weak_signs.json").write_text(json.dumps(out, indent=1, default=float))


if __name__ == "__main__":
    main(*sys.argv[1:])
