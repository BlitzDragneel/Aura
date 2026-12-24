"""E194 how the five markets change (plan edges/plans/E194_regimes.md). Usage: python -m edges.lead.e194_regimes <daily csv dir> <E183 zip dir>"""
import json, sys
from pathlib import Path
import numpy as np, pandas as pd
from edges.lead import e183_volume_accum_dist as e
from edges.lead.e193_index_dip_daily import ROOT, load, prep


def trend(x):
    g = x.c / x.s200 - 1; s = pd.Series(np.where(g > .02, 1., np.where(g < -.02, -1., np.nan)), index=x.index).ffill(); return s.where(x.s200.notna())


def main(z, zz):
    b = e.clean(e.perp(zz, "BTCUSDT", "1h")).resample("1D").agg(dict(o="first", h="max", l="min", c="last")).dropna()
    X = {"NAS100": load(z, "NDX"), "US30": load(z, "DJI"), "Gold": load(z, "GCF"), "Silver": load(z, "SIF"), "Bitcoin": prep(b)}
    F = {n: load(z, k).c for n, k in (("VIX", "VIX"), ("Dollar", "DX-Y.NYB"), ("Yield10", "TNX")) if (Path(z) / f"{k}.csv").exists()}; out = {}
    for n, x in X.items():
        s = trend(x); v = (x.atr / x.c); rel = v / v.rolling(252, min_periods=120).median(); m = pd.Series(np.where(rel > 1.25, "WILD", np.where(rel < .8, "CALM", "NORMAL")), index=x.index).where(rel.notna())
        r = x.c.pct_change(); k = s.dropna().index; s = s[k]; sw = s[(s != s.shift()) & s.shift().notna()]; yrs = (k[-1] - k[0]).days / 365.25; seg = (s != s.shift()).cumsum(); L = s.groupby(seg).size(); D = s.groupby(seg).first(); nx = r.shift(-1)
        o = dict(years=round(yrs, 1), up_share=round((s > 0).mean(), 3), switches_per_year=round(len(sw) / yrs, 1), up_days_median=int(L[D > 0].median()), down_days_median=int(L[D < 0].median()), longest_up=int(L[D > 0].max()), longest_down=int(L[D < 0].max()), same_a_month_later=round((s == s.shift(-21))[:-21].mean(), 3))
        for q, nm in ((1, "UP"), (-1, "DOWN")):
            d = nx[k][s == q]; o[nm] = dict(next_day_bp=round(d.mean() * 1e4, 1), per_year_pct=round(d.mean() * (365 if n == "Bitcoin" else 252) * 100, 1), swing_pct=round(v[k][s == q].mean() * 100, 2))
            t = sw[sw == q].index; f = (x.c.shift(-20) / x.c - 1)[t]; o[nm]["after_switch_20d_pct"] = round(f.mean() * 100, 2); o[nm]["after_switch_kept_going"] = round(((f * q) > 0).mean(), 3); o[nm]["switches"] = len(t)
        o["mood"] = {a: dict(share=round((m == a).sum() / m.notna().sum(), 3), big_day_2pct=round((r.shift(-1).abs()[m == a] > .02).mean(), 3)) for a in ("CALM", "NORMAL", "WILD")}
        mm = m.dropna(); ms = (mm != mm.shift()).cumsum(); o["mood_changes_per_year"] = round((ms.max() - 1) / (len(mm) / (365 if n == "Bitcoin" else 252)), 1); o["wild_next_day_still_wild"] = round((mm.shift(-1)[mm == "WILD"] == "WILD").mean(), 3)
        o["with_switch"] = {}
        for f, c in F.items():
            c = c.reindex(x.index.union(c.index)).ffill().reindex(x.index); ch = (c / c.shift(20) - 1) * 100 if f != "Yield10" else c - c.shift(20)
            o["with_switch"][f] = dict(into_UP=round(ch.reindex(sw[sw > 0].index).mean(), 2), into_DOWN=round(ch.reindex(sw[sw < 0].index).mean(), 2), always=round(ch.reindex(k).mean(), 2))
        C = {}
        for f, c in {**{a: q for a, q in F.items() if a != "VIX"}, "NAS100": X["NAS100"].c}.items():
            if f == n: continue
            j = pd.concat([x.c, c], axis=1, join="inner").dropna(); q = (j.diff() if f == "Yield10" else j.pct_change()); q.iloc[:, 0] = j.iloc[:, 0].pct_change(); q = q.dropna(); q = q[q.index.year >= 2006]
            C[f] = {f"{y}-{y + 2}": round(g.iloc[:, 0].corr(g.iloc[:, 1]), 2) for y, g in q.groupby((q.index.year // 3) * 3) if len(g) > 60}
        o["moves_with"] = C; o["today"] = dict(date=str(x.index[-1].date()), trend="UP" if s.iloc[-1] > 0 else "DOWN", since=str(sw.index[-1].date()), vs200_pct=round((x.c.iloc[-1] / x.s200.iloc[-1] - 1) * 100, 1), mood=m.iloc[-1]); out[n] = o
        print(n); [print("   ", a, json.dumps(w, default=float)) for a, w in o.items()]
    (ROOT / "results" / "E194_regimes.json").write_text(json.dumps(out, indent=1, default=float))


if __name__ == "__main__":
    main(*sys.argv[1:3])
