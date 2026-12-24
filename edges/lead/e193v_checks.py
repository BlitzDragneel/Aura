"""E193-V checks on the frozen D3 rule (plan edges/plans/E193V_checks.md). Usage: python -m edges.lead.e193v_checks <daily csv dir>"""
import json, sys
import numpy as np, pandas as pd
from edges.lead import e193_index_dip_daily as d
from edges.lib import bt


def ok(t):
    p = [t[t.year <= 2004], t[(t.year > 2004) & (t.year <= 2015)], t[t.year > 2015]]
    return all(len(q) > 20 and q.net.mean() > 0 for q in p) and all(bt.tstat_weekly(q) >= 2 for q in p[1:])


def main(z):
    X = {n: d.load(z, k) for n, k in d.MAIN.items()}; g = np.random.default_rng(0); out = {}; hit = {}; n = 400; N = min(map(len, X.values()))
    RR = {m: d.rules(x) for m, x in X.items()}
    for _ in range(n):
        k = int(g.integers(60, N - 60)); w = []
        for r in ("D1", "D2", "D3", "D4", "D5"):
            T = []
            for m, x in X.items():
                a, b, s = RR[m][r]; roll = lambda v: pd.Series(np.roll(v.fillna(False).values.astype(bool), k), index=v.index); T.append(d.run(x, (roll(a), roll(b), s)))
            if ok(pd.concat(T)): w.append(r)
        for r in w: hit[r] = hit.get(r, 0) + 1
        hit["any"] = hit.get("any", 0) + bool(w)
    out["luck"] = dict(draws=n, passes=hit, any_share=round(hit["any"] / n, 4))
    R = {m: d.run(x, RR[m]["D3"]) for m, x in X.items()}
    for m, k in (("NAS100", "NQ"), ("US30", "YM")):
        q = pd.read_csv(d.ROOT / "data" / f"yahoo_1h_{k}.csv", parse_dates=["t"]).dropna(subset=["c"]); ny = q.t.dt.tz_convert("America/New_York"); c = q[ny.dt.hour == 16].c; c.index = [str(v) for v in ny[ny.dt.hour == 16].dt.date]
        c = c[~c.index.duplicated()]; t = R[m]; t = t[t.time >= "2024-08-01"]; idx = X[m].index; rows = []
        for _, v in t.iterrows():
            a, b = str(v.time.date()), str(idx[idx.get_loc(v.time) + int(v.bars)].date())
            if a in c.index and b in c.index: rows.append((v.gross, c[b] / c[a] - 1))
        rows = np.array(rows); out[f"real_entry_{m}"] = dict(n=len(rows), of=len(t), index_bp=round(rows[:, 0].mean() * 1e4, 1), futures_bp=round(rows[:, 1].mean() * 1e4, 1), biggest_gap_bp=round(np.abs(rows[:, 0] - rows[:, 1]).max() * 1e4, 1))
        x, t = X[m], R[m]; f = t[t.year > 2004]; s = f.net.sort_values(); cum = f.net.cumsum(); vol = (x.atr / x.c).reindex(f.time).values
        out[f"desc_{m}"] = dict(by_year={int(y): [len(v), round(v.net.sum() * 100, 1)] for y, v in f.groupby("year")}, without_best_5pct_bp=round(s[:-max(1, len(s) // 20)].mean() * 1e4, 1), worst_run_pct=round((cum - cum.cummax()).min() * 100, 1),
                                quiet_bp=round(f.net[vol < np.median(vol)].mean() * 1e4, 1), wild_bp=round(f.net[vol >= np.median(vol)].mean() * 1e4, 1),
                                stop3=[d.st(q) for q in (lambda u: (u[(u.year > 2004) & (u.year <= 2015)], u[u.year > 2015]))(d.run(x, RR[m]["D3"], stop=3.))], per_year=round(len(f) / 22, 1),
                                today=dict(date=str(x.index[-1].date()), close=round(x.c.iloc[-1], 1), avg200=round(x.s200.iloc[-1], 1), avg5=round(x.s5.iloc[-1], 1), last4=x.c.tail(4).round(1).tolist(), atr=round(x.atr.iloc[-1], 1)), last_trades=[[str(v.time.date()), round(v.net * 100, 2)] for _, v in t.tail(6).iterrows()])
    (d.ROOT / "results" / "E193V_checks.json").write_text(json.dumps(out, indent=1, default=float))
    for k, v in out.items(): print(k, json.dumps(v, default=float))


if __name__ == "__main__":
    main(sys.argv[1])
