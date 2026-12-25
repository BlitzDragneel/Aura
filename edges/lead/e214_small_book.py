"""E214 four daily rules as one account, description (plan edges/plans/E214_small_book.md, md5 6288d7f4e384aae24c548b1ee97918f3). Usage: python -m edges.lead.e214_small_book <E193 dir> <E200 dir>"""
import json, sys
import numpy as np, pandas as pd
from edges.lead import e193_index_dip_daily as d
from edges.lead.e200_btc_trend import breakout
from edges.lead.e207_btc_after_nas import coin
from edges.siglab.btctrend import dip_position

A, B = "2015-05-01", "2026-12-24"


def held(c, p, size, cost, fin, fill=None):
    """daily account return per 1% risk: p = position after each close, size fixed at entry, whole trade cost at entry, financing by calendar day"""
    p = np.asarray(p, bool); r = c.pct_change().fillna(0).values; days = np.r_[0, np.diff(c.index.values).astype("timedelta64[D]").astype(int)]; out = np.zeros(len(c)); w = 0.; n = 0
    for i in range(len(c)):
        if i and p[i - 1]: out[i] += w * ((fill.get(i) if fill and i in fill else r[i]) - fin / 365 * days[i])
        if p[i] and not (i and p[i - 1]): w = .01 / size[i] if size[i] > 0 else 0.; out[i] -= w * cost; n += bool(w) and str(c.index[i]) >= A
    return pd.Series(out, c.index), n


def dip(x):
    m, ex, _ = d.rules(x)["D3"]; C, O, L, a = x.c.values, x.o.values, x.l.values, x.atr.values; p = np.zeros(len(C), bool); fill = {}; free = 0
    for i in np.flatnonzero(m.values):
        if i < free or i + 1 >= len(C): continue
        st = C[i] - 3 * a[i]
        for k in range(i + 1, min(i + 11, len(C))):
            if L[k] <= st: fill[k] = min(O[k], st) / C[k - 1] - 1; break
            if ex.values[k]: break
        p[i:k] = True; free = k
    return held(x.c, p, 3 * x.atr.values / C, d.COST, d.FIN, fill)


def turn(c):
    p = np.zeros(len(c), bool); m = c.index.year * 12 + c.index.month
    for u in np.unique(m)[1:-1]:
        i = np.flatnonzero(m == u)
        if i[-1] + 3 < len(c) and len(i) > 5: p[i[-5]:i[-1] + 3] = True                     # bought at the 5th last close, sold at the 3rd of the new month
    return held(c, p, 3 * c.pct_change().rolling(60).std().values, d.COST, d.FIN)


def stats(x):
    e = (1 + x).cumprod(); mth = (1 + x).groupby([x.index.year, x.index.month]).prod() - 1; y = (1 + x).groupby(x.index.year).prod() - 1
    return dict(a_year=round((e.iloc[-1] ** (365.25 / len(x)) - 1) * 100, 1), worst_drop=round(float((e / np.maximum(e.cummax(), 1) - 1).min()) * 100, 1), worst_month=round(float(mth.min()) * 100, 1), losing_months=round(float((mth < 0).mean()), 2), worst_year=round(float(y.min()) * 100, 1), losing_years=f"{int((y < 0).sum())}/{len(y)}")


def main(z, zc):
    nas, dow, b = d.load(z, "NDX"), d.load(z, "DJI"), coin(zc, "BTC"); sb = 3 * b.pct_change().rolling(60).std().values; t1, n1 = turn(nas.c); t2, n2 = turn(dow.c)
    R = {"NAS100 dip": dip(nas), "Turn of month": ((t1 + t2) / 2, n1), "BTC breakout": held(b, breakout(b, 20, 10), sb, .0014, .11), "BTC dip": held(b, dip_position(b), sb, .0014, .11)}
    ix = pd.date_range(A, B, inclusive="left", tz="UTC"); X = pd.DataFrame({k: v[0].reindex(ix).fillna(0) for k, v in R.items()}); yrs = len(ix) / 365.25; out = dict(trades_a_year={k: round(v[1] / yrs, 1) for k, v in R.items()}, months_with_no_day_in_the_market=int(((X != 0).any(axis=1).groupby([X.index.year, X.index.month]).sum() == 0).sum()), months=round(yrs * 12), weekly_correlation=X.resample("W").sum().corr().round(2).to_dict())
    out["one_rule_at_1pct"] = {k: stats(X[k]) for k in X}; out["book"] = {f"{r}%": stats(X.sum(axis=1) * r) for r in (1, 2, 3, 5)}; out["index_rules_only_1pct"] = stats(X.iloc[:, :2].sum(axis=1)); out["by_year_1pct"] = {int(k): round(float(v) * 100, 1) for k, v in ((1 + X.sum(axis=1)).groupby(X.index.year).prod() - 1).items()}
    g = np.random.default_rng(0); n = len(X); k = n // 60 + 1; I = (g.integers(0, n - 60, (2000, k))[:, :, None] + np.arange(60)).reshape(2000, -1)[:, :365]                   # one future year
    for lab, h in (("as it was", 0), ("average halved", .5)):
        v = X.sum(axis=1).values - h * X.sum(axis=1).mean(); q = {}
        for r in (1, 2, 3, 5): e = np.cumprod(1 + r * v[I], axis=1); y = e[:, -1] - 1; dd = (e / np.maximum(np.maximum.accumulate(e, axis=1), 1) - 1).min(axis=1); q[f"{r}%"] = dict(one_year_5_50_95=[round(float(a) * 100, 1) for a in np.percentile(y, (5, 50, 95))], losing=round(float((y < 0).mean()), 2), drop_1_in_20=round(float(np.percentile(dd, 5)) * 100, 1))
        out["next_year, " + lab] = q
    (d.ROOT / "results" / "E214_small_book.json").write_text(json.dumps(out, indent=1)); print(json.dumps(out, indent=1))


if __name__ == "__main__":
    main(*sys.argv[1:])
