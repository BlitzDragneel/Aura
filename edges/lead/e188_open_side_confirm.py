"""E188 frozen rule F0 on unseen data (plan edges/plans/E188_open_side_confirm.md).
Usage: python -m edges.lead.e188_open_side_confirm <dir with spot/ perp/ y/> <E183 zip dir>"""
import json, sys
from pathlib import Path
import numpy as np, pandas as pd
from edges.lead import e183_volume_accum_dist as e
from edges.lead.e187_day_open_map import days, keep, walk
from edges.lib import bt

PLAN = "e34cd8c4fb11343e27b856a49b2d218d"


def f0(m, x, cost, T=None, late=None):
    """Same rule as E187 F0. cost: price units (float) or fraction of price ('bp' tuple). late: 15m bars, enter 15 min later."""
    crypto = m[:3] in ("BTC", "ETH"); T = T or (4 if crypto else 9)
    D = days("BTCUSD" if crypto else m, x); rg = [g.h.max() - g.l.min() for _, g in D]; out = []
    for i in range(14, len(D)):
        d, g = D[i]; adr = float(np.mean(rg[i - 14:i])); o = g.o.iloc[0]; k = int((g.hr.values < T).sum())
        if k < 2 or k >= len(g):
            continue
        q = (g.c.iloc[k - 1] - o) / adr
        if abs(q) < .25:
            continue
        s = float(np.sign(q)); c = (cost[0] * o if isinstance(cost, tuple) else cost) / adr
        z = g
        if late is not None:
            z = late[(late.index >= g.index[k] + pd.Timedelta("15min")) & (late.index < g.index[0] + pd.Timedelta("24h"))]; kk = 0
            if not len(z):
                continue
        else:
            kk = k
        a = [(z[f].values - o) / adr for f in "ohlc"]
        out.append(dict(m=m, time=pd.Timestamp(str(d)[:10], tz="UTC"), net=walk(*a, kk, s, 0.0) - c, cost=c, risk=abs(a[0][kk])))
    return pd.DataFrame(out)


def st(t):
    b = t.net.sort_values(); n = max(1, int(len(t) * .05))
    return dict(n=len(t), mean=round(t.net.mean(), 3), t=round(float(bt.tstat_weekly(t)), 2), win=round((t.net > 0).mean(), 3), without_best_5pct=round(b[:-n].mean(), 3), double_cost=round((t.net - t.cost).mean(), 3),
                R=round(float((t.net / t.risk.clip(lower=.05)).mean()), 3))


def main(d, z):
    d = Path(d); P = lambda s, f: e.clean(e.perp(d / f, s, "1h"))
    Y = lambda k: keep(pd.read_csv(d / "y" / f"{k}.csv", parse_dates=["t"]).set_index("t"))
    G = {"a": {"BTC spot 2017-19": f0("BTC spot 2017-19", P("BTCUSDT", "spot"), (.001,)), "ETH spot 2017-19": f0("ETH spot 2017-19", P("ETHUSDT", "spot"), (.001,))},
         "b": {"ETH perp 2020-26": f0("ETH perp 2020-26", P("ETHUSDT", "perp"), (.0003,))},
         "c": {"Oil": f0("Oil", Y("CL"), .04), "Euro": f0("Euro", Y("6E"), .0001)}}
    out = {k: dict(all=st(pd.concat(v.values())), **{m: st(t) for m, t in v.items()}) for k, v in G.items()}
    pool = pd.concat([t for v in G.values() for t in v.values()]); out["pooled"] = st(pool)
    out["PASS"] = bool(out["pooled"]["mean"] > 0 and out["pooled"]["t"] >= 2 and out["a"]["all"]["mean"] > 0 and out["c"]["all"]["mean"] > 0)
    bt.log_attempt(PLAN, "E188 F0", "unseen", out["pooled"])
    b1, b15 = e.clean(e.perp(z, "BTCUSDT", "1h")), e.clean(e.perp(z, "BTCUSDT", "15m"))
    K = {"BTC known": f0("BTC known", b1, 10.0), "BTC known, 15m bars, 15 min late": f0("BTC known", b1, 10.0, late=b15), "Gold known": f0("Gold", keep(e.yahoo("GC")), .2), "NAS100 known": f0("NAS", keep(e.yahoo("NQ")), 1.5), "US30 known": f0("US", keep(e.yahoo("YM")), 2.0)}
    out["known_data"] = {k: st(t) for k, t in K.items()}
    y = K["BTC known"]; out["btc_by_year"] = {str(a): [len(g), round(g.net.mean(), 3)] for a, g in y.groupby(y.time.dt.year)}
    Path(e.ROOT / "results" / "E188_open_side_confirm.json").write_text(json.dumps(out, indent=1, default=float))
    for k, v in out.items():
        print(k, v if not isinstance(v, dict) or k in ("pooled", "btc_by_year") else ""); [print("   ", a, b) for a, b in v.items()] if isinstance(v, dict) and k not in ("pooled", "btc_by_year") else None


if __name__ == "__main__":
    main(*sys.argv[1:3])
