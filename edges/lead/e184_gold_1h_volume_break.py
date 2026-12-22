"""E184 (plan edges/plans/E184_gold_1h_volume_break.md): E183 rule A2 on older COMEX gold hourly bars (Yahoo GC=F).
Usage: python -m edges.lead.e184_gold_1h_volume_break"""
import json
import numpy as np
from edges.lead import e183_volume_accum_dist as e
from edges.lib import bt

x = e.clean(e.yahoo("GC")); x = x[x.index < "2025-12-11"]
r = x.c.pct_change().abs()
sig, stop, rr, hold = e.signals(x)["A2"]
t = e.trades(x, sig, np.asarray(stop), rr, hold, e.SPREAD["XAUUSD"])
half = x.index[len(x) // 2]
g = dict(bars=len(x), start=str(x.index[0]), end=str(x.index[-1]), spike_and_return=int(((r > .01) & (r.shift(-1) > .01)).sum()),
         median_volume={str(k): float(v) for k, v in x.v.groupby(x.index.strftime("%Y-%m")).median().items()}, worst_R=float(t.net.min()),
         all=e.st(t), h1=e.st(t[t.time < half]), h2=e.st(t[t.time >= half]))
g["PASS"] = bool(g["all"]["R"] > 0 and g["all"]["t"] >= 2 and g["h1"]["R"] > 0 and g["h2"]["R"] > 0)
bt.log_attempt("6b9087f211fa447b295ebb75e9294cd8", "E184 XAUUSD Yahoo", g["start"][:10] + ".." + g["end"][:10], g["all"])
(e.ROOT / "results" / "E184_gold_1h_volume_break.json").write_text(json.dumps(g, indent=1))
print(json.dumps(g))
