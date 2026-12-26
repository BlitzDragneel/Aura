"""E229 fear gauge switch on the share trades (plan edges/plans/E229_fear_gauge_switch.md). Usage: python -m edges.lead.e229_fear_gauge_switch <Yahoo json dir: VIX VIX3M> <E193 dir> <E197 dir>"""
import json, sys
from pathlib import Path
import numpy as np, pandas as pd
from edges.lead import e193_index_dip_daily as d, e214_small_book as b
from edges.lib import bt

PLAN = "55d4b9614fc2c473d785ea95ce2369c7"
A, B = "2006-07-17", "2026-12-24"; real_held = b.held


def close(z, k):
    r = json.load(open(Path(z) / f"{k}.json"))["chart"]["result"][0]; i = pd.to_datetime(r["timestamp"], unit="s", utc=True).tz_convert("America/New_York").strftime("%Y-%m-%d")
    x = pd.Series(r["indicators"]["quote"][0]["close"], pd.DatetimeIndex(i.tolist()).tz_localize("UTC")).dropna(); return x[~x.index.duplicated()]


class Rule:
    """one E214 rule on one market with its position kept, so that a switch can be laid over it quickly"""
    def __init__(s, make):
        def grab(c, p, size, cost, fin, fill=None): s.a = (c, np.asarray(p, bool), np.asarray(size, float), cost, fin, fill or {}); return real_held(c, p, size, cost, fin, fill)
        b.held = grab
        try: whole = make()[0]
        finally: b.held = real_held
        c, s.p, z, s.cost, fin, fill = s.a; r = c.pct_change().fillna(0).values.copy(); r[list(fill)] = list(fill.values()); s.ix = c.index
        s.r = r - fin / 365 * np.r_[0, np.diff(c.index.values).astype("timedelta64[D]").astype(int)]; s.w = np.where(z > 0, .01 / np.where(z > 0, z, 1), 0.)
        assert np.allclose(s.go(np.ones(len(r), bool)), whole.values, atol=1e-12)
    def go(s, on):
        p = s.p & on; e = p & ~np.r_[False, p[:-1]]; w = s.w[np.maximum.accumulate(np.where(e, np.arange(len(p)), 0))] * p; return np.r_[0, w[:-1]] * s.r - e * w * s.cost


def main(y, z, z7):
    v, m = close(y, "VIX"), close(y, "VIX3M"); v = v.reindex(m.index); sw = (v < m)[v.notna()]; sw = sw[(sw.index >= A) & (sw.index < B)]; S = sw.values; print("switch days", len(S), "off", round(float(1 - S.mean()), 3), sw.index[0].date(), sw.index[-1].date())
    def book(files):
        """list of (rule, weight, place of the switch day for each row)"""
        out = []
        for path, home in files:
            x = d.load(path.parent, path.stem); x = x[x.index < B]; j = sw.index.searchsorted(x.index, side="right" if home else "left") - 1
            for name, make, k in (("dip", lambda: b.dip(x), 1), ("turn", lambda: b.turn(x.c), .5)):
                if home and name == "dip" and path.stem == "DJI": continue
                out.append((name, Rule(make), k if home else k / 16, j))
        return out
    days = pd.date_range(A, B, inclusive="left", tz="UTC")
    def ret(bk, S, only=None):
        t = np.zeros(len(days))
        for name, r, k, j in bk:
            if only in (None, name): q = r.go(np.where(j >= 0, S[np.maximum(j, 0)], True)); a = r.ix.searchsorted(days[0]); np.add.at(t, days.get_indexer(r.ix[a:]), q[a:] * k)
        return t
    sh = lambda x: float(x.mean() / x.std() * np.sqrt(365.25)); P = np.digitize(days.year, [2013, 2019]); ones = np.ones(len(S), bool); g = np.random.default_rng(0); out = {}
    dd = lambda x: float((np.cumprod(1 + x) / np.maximum(np.maximum.accumulate(np.cumprod(1 + x)), 1) - 1).min() * 100)
    home = [(Path(z) / f"{k}.csv", True) for k in ("NDX", "DJI")]; away = [(Path(z) / f"{k}.csv", False) for k in ("GDAXI", "N225", "FTSE", "AXJO", "GSPTSE", "HSI")] + [(f, False) for f in sorted(Path(z7).glob("*.csv"))]; assert len(away) == 16
    for lab, files in (("home", home), ("foreign", away)):
        bk = book(files); w, s = ret(bk, ones), ret(bk, S); luck = [sh(ret(bk, np.roll(S, int(g.integers(60, len(S) - 60))))) for _ in range(1000)]
        o = dict(whole=sh(w), switched=sh(s), whole_a_year=w.mean() * 36525, switched_a_year=s.mean() * 36525, worst_drop=[dd(w), dd(s)], periods=[[sh(w[P == p]), sh(s[P == p])] for p in range(3)], beats_shifts=float(np.mean(sh(s) > np.array(luck))),
                 days_in_market=[int((w != 0).sum()), int((s != 0).sum())], rules={k: [sh(ret(bk, ones, k)), sh(ret(bk, S, k))] for k in ("dip", "turn")}, removed_a_year=float((w - s).mean() * 36525))
        out[lab] = o; print(lab); [print("   ", a, np.round(c, 2) if not isinstance(c, dict) else {k: np.round(q, 2).tolist() for k, q in c.items()}) for a, c in o.items()]
    h, f = out["home"], out["foreign"]; out["PASS"] = bool(all(q > a for a, q in h["periods"]) and h["switched_a_year"] >= h["whole_a_year"] and h["beats_shifts"] > .95 and f["switched"] > f["whole"] and f["beats_shifts"] > .95)
    print("PASS" if out["PASS"] else "FAIL"); bt.log_attempt(PLAN, "E229 switch", "all", out); (d.ROOT / "results" / "E229_fear_gauge_switch.json").write_text(json.dumps(out, indent=1, default=float))


if __name__ == "__main__":
    main(*sys.argv[1:])
