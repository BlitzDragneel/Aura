"""E193 daily dip-buying on indices (plan edges/plans/E193_index_dip_daily.md). Usage: python -m edges.lead.e193_index_dip_daily <dir of daily csv> [E183 zip dir]"""
import json, sys
from pathlib import Path
import numpy as np, pandas as pd
from edges.lib import bt

PLAN = "0ef95dee94dd85b0bbd7456ad6d1b0f1"
ROOT = Path(__file__).resolve().parents[1]
MAIN = {"NAS100": "NDX", "US30": "DJI"}
UNSEEN = {"S&P500": "GSPC", "Russell": "RUT", "DAX": "GDAXI", "Nikkei": "N225", "FTSE": "FTSE", "ASX": "AXJO", "TSX": "GSPTSE", "HangSeng": "HSI"}
INFO = {"Gold": "GCF", "Silver": "SIF"}
FIN, COST = .065 / 365, .0003


def prep(x):
    d = x.c.diff(); up, dn = d.clip(lower=0), -d.clip(upper=0)
    a = up.ewm(alpha=.5, adjust=False).mean(); b = dn.ewm(alpha=.5, adjust=False).mean()
    x["rsi"] = (100 * a / (a + b)).fillna(50); x["s200"] = x.c.rolling(200).mean(); x["s5"] = x.c.rolling(5).mean()
    x["ibs"] = ((x.c - x.l) / (x.h - x.l)).where(x.h > x.l); x["d3"] = (d < 0) & (d.shift() < 0) & (d.shift(2) < 0)
    tr = pd.concat([x.h - x.l, (x.h - x.c.shift()).abs(), (x.l - x.c.shift()).abs()], axis=1).max(axis=1); x["atr"] = tr.rolling(14).mean()
    return x


def rules(x):
    up = x.c > x.s200; ok = x.s200.notna()
    hi = x.c > x.s5
    return {"D1": (ok & up & (x.rsi < 10), hi, 1), "D2": (ok & up & (x.ibs < .2), x.c > x.h.shift(), 1), "D3": (ok & up & x.d3, hi, 1),
            "D4": (ok & ~up & (x.rsi > 90), x.c < x.s5, -1), "D5": (ok & (x.rsi < 10), hi, 1)}


def run(x, r, late=0, stop=0.):
    m, ex, sd = r; T = x.index; C, O, H, L, A = (x[k].values for k in ("c", "o", "h", "l", "atr")); m, ex = m.values, ex.values; out = []; free = 0
    for i in np.flatnonzero(m):
        e = i + late
        if e < free or e + 1 >= len(C):
            continue
        px = None
        for k in range(e + 1, min(e + 11, len(C))):
            if stop and L[k] <= C[e] - stop * A[i]:
                px = min(O[k], C[e] - stop * A[i]); break
            if ex[k]:
                break
        px = C[k] if px is None else px; days = (T[k] - T[e]).days
        out.append((T[e], sd * (px / C[e] - 1), k - e, days, sd * 1.)); free = k
    t = pd.DataFrame(out, columns=["time", "gross", "bars", "days", "side"]); t["net"] = t.gross - COST - np.where(t.side > 0, FIN * t.days, 0.); t["year"] = t.time.dt.year
    return t


def excess(x, t):
    """subtract the market's own average daily drift above (longs) / below (shorts) the 200-day average, same period, for as many days"""
    ret = x.c.pct_change().shift(-1); p = pd.cut(x.index.year, [0, 2004, 2015, 2100], labels=False); up = x.c > x.s200; t = t.copy(); q = pd.cut(t.year, [0, 2004, 2015, 2100], labels=False)
    mu = [[ret[(p == k) & (up == u) & x.s200.notna()].mean() for u in (False, True)] for k in range(3)]
    t["net"] = [g - s * mu[int(k)][int(s > 0)] * b for g, s, k, b in zip(t.gross, t.side, q, t.bars)]
    return t


def st(t):
    if len(t) < 5:
        return dict(n=len(t))
    return dict(n=len(t), bp=round(t.net.mean() * 1e4, 1), t=round(float(bt.tstat_weekly(t)), 2), win=round((t.net > 0).mean(), 3), gross=round(t.gross.mean() * 1e4, 1), worst=round(t.net.min() * 100, 1), days=round(t.days.mean(), 1))


def load(d, k):
    x = pd.read_csv(Path(d) / f"{k}.csv", parse_dates=["t"]).set_index("t"); x.index = x.index.tz_localize("UTC"); return prep(x[(x.c > 0) & (x.l > 0)])


def main(d):
    X = {n: load(d, k) for n, k in {**MAIN, **UNSEEN, **INFO}.items() if (Path(d) / f"{k}.csv").exists()}; out = dict(data={n: [len(x), str(x.index[0].date()), str(x.index[-1].date())] for n, x in X.items()})
    P = lambda t: dict(disc=st(t[t.year <= 2004]), val=st(t[(t.year > 2004) & (t.year <= 2015)]), final=st(t[t.year > 2015]))
    for r in ("D1", "D2", "D3", "D4", "D5"):
        R = {n: run(x, rules(x)[r]) for n, x in X.items()}; m = pd.concat([R[n] for n in MAIN]); o = dict(main=P(m), by_market={n: P(R[n]) for n in MAIN})
        ex = pd.concat([excess(X[n], R[n]) for n in MAIN]); o["excess_2005on"] = st(ex[ex.year > 2004])
        late = pd.concat([run(X[n], rules(X[n])[r], late=1) for n in MAIN]); o["one_day_late"] = P(late)
        if r in ("D1", "D2", "D3"):
            o["with_stop"] = P(pd.concat([run(X[n], rules(X[n])[r], stop=3.) for n in MAIN]))
        un = [n for n in UNSEEN if n in R]; u = pd.concat([R[n] for n in un]); u = u[u.year > 2004]; o["unseen_2005on"] = st(u); o["unseen_each"] = {n: [int((R[n].year > 2004).sum()), round(R[n][R[n].year > 2004].net.mean() * 1e4, 1)] for n in un}
        uf = pd.concat([excess(X[n], R[n]) for n in un]); o["unseen_excess_2005on"] = st(uf[uf.year > 2004]); o["info"] = {n: P(R[n]) for n in INFO if n in R}
        a = o["main"]; pos = sum(v[1] > 0 for v in o["unseen_each"].values())
        o["PASS"] = bool(all(a[k]["bp"] > 0 for k in a) and a["val"]["t"] >= 2 and a["final"]["t"] >= 2 and o["excess_2005on"]["bp"] > 0 and o["excess_2005on"]["t"] >= 2 and o["unseen_2005on"]["t"] >= 2 and pos >= 6)
        out[r] = o; bt.log_attempt(PLAN, f"E193 {r}", "all", o); print(r, "PASS" if o["PASS"] else "FAIL")
        for k, v in o.items():
            if k != "PASS": print("   ", k, json.dumps(v, default=float))
    print(out["data"]); (ROOT / "results" / "E193_index_dip_daily.json").write_text(json.dumps(out, indent=1, default=float))


if __name__ == "__main__":
    main(sys.argv[1])
