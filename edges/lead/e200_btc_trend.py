"""E200 Bitcoin trend trades, days to weeks (plan edges/plans/E200_btc_trend.md). Usage: python -m edges.lead.e200_btc_trend <daily csv dir>"""
import json, sys
from pathlib import Path
import numpy as np, pandas as pd
from edges.lib import bt

PLAN = "0728e4f390edc0a2cf555f1f2fa9b9bf"
RULES = ["T1", "T2", "T3", "T4", "T5"]; FEE = .0007; ROOT = Path(__file__).resolve().parents[1]
SECOND = "ETH LTC XRP XLM XMR DASH ETC ZEC NEO BCH DOGE".split()


def nw(e, X, lags=10):
    """OLS with Newey-West errors: coefficients and t of the first column"""
    b = np.linalg.lstsq(X, e, rcond=None)[0]; u = X * (e - X @ b)[:, None]; S = u.T @ u
    for k in range(1, lags + 1): g = u[k:].T @ u[:-k]; S += (1 - k / (lags + 1)) * (g + g.T)
    A = np.linalg.pinv(X.T @ X); V = A @ S @ A; return float(b[0]), float(b[0] / np.sqrt(V[0, 0])) if V[0, 0] > 0 else 0.


def mean_t(r): return nw(r, np.ones((len(r), 1)))
def alpha_t(r, h): return nw(r, np.c_[np.ones(len(r)), h])


def breakout(c, a, b, short=False):
    hi, lo, xh, xl = (f.shift().values for f in (c.rolling(a).max(), c.rolling(a).min(), c.rolling(b).max(), c.rolling(b).min())); v = c.values; p = np.zeros(len(v)); s = 0
    for i in range(len(v)):
        if s > 0 and v[i] < xl[i] or s < 0 and v[i] > xh[i]: s = 0
        if v[i] > hi[i]: s = 1
        elif short and v[i] < lo[i]: s = -1
        p[i] = s
    return p


def positions(c):
    m = pd.Series(np.where(c.index.weekday == 0, (c > c.shift(28)).astype(float), np.nan), index=c.index).ffill().fillna(0).values
    return {"T1": breakout(c, 20, 10), "T2": breakout(c, 55, 20), "T3": breakout(c, 100, 50), "T4": m, "T5": breakout(c, 20, 10, True)}


def net(c, p, fin=.11):
    r = c.pct_change().fillna(0).values; q = np.r_[0, p[:-1]]; return q * r - np.abs(np.diff(np.r_[0, q])) * FEE - (q > 0) * fin / 365


P = lambda y: {"to2018": y <= 2018, "2019-22": (y > 2018) & (y <= 2022), "2023-26": y > 2022}


def bar(n, y): return all(n[k].mean() > 0 for k in P(y).values()) and mean_t(n)[1] >= 3 and mean_t(n[y > 2022])[1] >= 2


def load(z, k):
    x = pd.read_csv(Path(z) / f"{k}-USD.csv", parse_dates=["t"]).set_index("t").c.astype(float); x = x[x > 0]; return x[x.index < "2026-12-24"].asfreq("D").ffill()


def ann(r): return round(float(r.mean() * 365 * 100), 1)
def dd(r): e = np.cumprod(1 + r); return round(float((e / np.maximum.accumulate(e) - 1).min() * 100), 1)


def main(z):
    c = load(z, "BTC"); y = c.index.year.values; pos = positions(c); hold = net(c, np.ones(len(c))); g = np.random.default_rng(0); hits = dict.fromkeys(RULES + ["any"], 0); n = 1000
    for _ in range(n):
        k = int(g.integers(120, len(c) - 120)); w = [r for r in RULES if bar(net(c, np.roll(pos[r], k)), y)]
        for r in w: hits[r] += 1
        hits["any"] += bool(w)
    C = {k: load(z, k) for k in SECOND if (Path(z) / f"{k}-USD.csv").exists()}; PC = {k: positions(v) for k, v in C.items()}
    H = pd.DataFrame({k: pd.Series(net(v, np.ones(len(v))), index=v.index)[100:] for k, v in C.items()}).mean(axis=1)
    out = dict(span=[str(c.index[0].date()), str(c.index[-1].date()), len(c)], luck=dict(draws=n, hits=hits), hold=dict(ann=ann(hold), t=round(mean_t(hold)[1], 2), dd=dd(hold), **{k: ann(hold[m]) for k, m in P(y).items()}), coins={k: [str(v.index[0].date()), len(v)] for k, v in C.items()})
    print(json.dumps({k: out[k] for k in ("span", "luck", "hold", "coins")}))
    for r in RULES:
        a = net(c, pos[r]); al, at = alpha_t(a, hold); S2 = pd.DataFrame({k: pd.Series(net(v, PC[k][r]), index=v.index)[100:] for k, v in C.items()}); s = S2.mean(axis=1); sa = alpha_t(s.values, H.values); late = s[s.index.year > 2022]
        o = dict(ann=ann(a), t=round(mean_t(a)[1], 2), dd=dd(a), **{k: [ann(a[m]), round(mean_t(a[m])[1], 2)] for k, m in P(y).items()}, alpha=[round(al * 365 * 100, 1), round(at, 2)], alpha_2023on=[round(v, 2) for v in (lambda q: (q[0] * 36500, q[1]))(alpha_t(a[y > 2022], hold[y > 2022]))],
                 broker25=[ann(net(c, pos[r], .25)), ann(net(c, pos[r], .25)[y > 2022])], in_market=round(float(np.mean(pos[r] != 0)), 2), entries_per_year=round(float((np.diff(pos[r]) != 0).sum() / 2 / (len(c) / 365)), 1),
                 second=dict(ann=ann(s), t=round(mean_t(s.values)[1], 2), alpha_t=round(sa[1], 2), since2023=[ann(late), round(mean_t(late.values)[1], 2)], up=f"{int((S2.mean() > 0).sum())}/{S2.shape[1]}"))
        o["PASS"] = bool(bar(a, y) and at >= 2 and hits["any"] / n < .05 and o["second"]["t"] >= 2 and sa[1] >= 2); out[r] = o; bt.log_attempt(PLAN, f"E200 {r}", "all", o); print(r, json.dumps(o))
    (ROOT / "results" / "E200_btc_trend.json").write_text(json.dumps(out, indent=1))


if __name__ == "__main__":
    main(sys.argv[1])
