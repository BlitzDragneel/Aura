"""E197 E196's two near misses on indices never used before (plan edges/plans/E197_fresh_indices.md). Usage: python -m edges.lead.e197_fresh_indices <csv dir> <dir with VIX.csv>"""
import json, sys
from pathlib import Path
import pandas as pd
from edges.lead import e193_index_dip_daily as d, e196_nas_daily_pack as p
from edges.lib import bt

PLAN = "63329a832f7b401c341732ccd2a996fb"
M = {"CAC40": "FCHI", "EuroStoxx50": "STOXX50E", "IBEX": "IBEX", "SMI": "SSMI", "AEX": "AEX", "KOSPI": "KS11", "Taiwan": "TWII", "Sensex": "BSESN", "Bovespa": "BVSP", "Mexico": "MXX"}


def main(z, zv):
    X, dropped = {}, []
    for n, k in M.items():
        x = d.load(z, k) if (Path(z) / f"{k}.csv").exists() else None
        if x is None or (x.index[-1] - x.index[0]).days < 3650: dropped.append(n)
        else: X[n] = x
    vix = d.load(zv, "VIX").c; out = dict(dropped=dropped, span={n: [len(x), str(x.index[0].date()), str(x.index[-1].date())] for n, x in X.items()})
    for r in ("R7", "R5", "D3"):
        T = {n: (d.run(x, d.rules(x)["D3"]) if r == "D3" else p.run(x, p.rules(x, vix, False)[r])) for n, x in X.items()}
        T = {n: t.assign(up=True) if r == "D3" else t for n, t in T.items()}; cut = lambda t: t[t.year > 2004]
        a, e = pd.concat([cut(t) for t in T.values()]), pd.concat([cut(p.excess(X[n], t)) for n, t in T.items()]); each = {n: [len(cut(t)), round(cut(t).net.mean() * 1e4, 1)] for n, t in T.items()}
        o = dict(net=d.st(a), excess=d.st(e), val=d.st(a[a.year <= 2015]), final=d.st(a[a.year > 2015]), each=each, positive=f"{sum(v[1] > 0 for v in each.values())}/{len(each)}")
        o["PASS"] = bool(o["net"]["t"] >= 2.24 and o["excess"]["t"] >= 2.24 and sum(v[1] > 0 for v in each.values()) >= .7 * len(each)) if r != "D3" else "info"
        out[r] = o; bt.log_attempt(PLAN, f"E197 {r}", "2005+", o); print(r, json.dumps(o, default=float))
    print(out["dropped"], out["span"]); (d.ROOT / "results" / "E197_fresh_indices.json").write_text(json.dumps(out, indent=1, default=float))


if __name__ == "__main__":
    main(*sys.argv[1:3])
