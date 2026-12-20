"""E171 intraday lead-lag (plan edges/plans/E171_leadlag.md). Usage: python -m edges.lead.e171_leadlag <yahoo_parquet> <state_dir>"""
import json, sys
from pathlib import Path
import numpy as np, pandas as pd
from edges.lib import bt
from edges.lead.e168_abs_bigmove import frame

PLAN = "f0f426be87371e47762ee54270fad563"
COST = {"BTC": 0.0014, "GC=F": 0.0004, "SI=F": 0.0008, "NQ=F": 0.0002}
RULES = {"L1": ("NQ=F", "BTC", 1), "L2": ("ES=F", "BTC", 1), "L3": ("DX-Y.NYB", "GC=F", -1), "L4": ("^TNX", "GC=F", -1),
         "L5": ("BTC", "NQ=F", 1), "L6": ("GC=F", "SI=F", 1), "L7": ("DX-Y.NYB", "SI=F", -1), "L8": ("NQ=F", "GC=F", 1)}


def grid_closes(s, tol="5min"):
    """closes indexed by bar END time; drop partial (non-round) bars; asof onto an hourly grid (within 5 min)."""
    s = s[(s.index.second == 0)]
    end = s.index + pd.Timedelta("1h")
    e = pd.Series(s.values, index=end).sort_index()
    G = pd.date_range(e.index.min().ceil("h"), e.index.max().floor("h"), freq="h", tz="UTC")
    idx = e.index.get_indexer(G, method="pad")
    ok = (idx >= 0) & ((G - e.index[np.clip(idx, 0, None)]) <= pd.Timedelta(tol))
    return pd.Series(np.where(ok, e.values[np.clip(idx, 0, None)], np.nan), index=G)


def dstat(x, t):
    x = pd.Series(np.asarray(x, float)); d = pd.Series(t).dt.floor("D").values
    if len(x) < 5:
        return dict(n=int(len(x)), avg_bp=None, t=None)
    mu = x.mean(); g = (x - mu).groupby(d).sum(); var = (g ** 2).sum() / len(x) ** 2
    return dict(n=int(len(x)), avg_bp=round(float(mu) * 1e4, 2), t=round(float(mu / np.sqrt(var)), 2) if var > 0 else None)


def main(yp, state):
    Y = pd.read_parquet(yp)
    C = {k: grid_closes(Y[k].dropna(), "59min" if k == "^TNX" else "5min") for k in Y}   # ^TNX bars start at :20: use its last finished bar (past only)
    b = frame("BTCUSD", state).c
    C["BTC"] = b.resample("1h").last().reindex(pd.date_range(b.index.min().ceil("h"), b.index.max().floor("h"), freq="h", tz="UTC")).shift(1)  # close of the hour ENDING at the label (15m bars labelled by open)
    G = pd.DataFrame(C)
    out = {}
    for name, (lead, tgt, sgn) in RULES.items():
        r_lead = G[lead] / G[lead].shift(1) - 1
        thr = r_lead.abs().rolling(24 * 20, min_periods=60).quantile(0.7).shift(1)
        fwd = G[tgt].shift(-1) / G[tgt] - 1
        D = pd.DataFrame(dict(sig=np.where(r_lead.abs() > thr, sgn * np.sign(r_lead), 0), fwd=fwd)).dropna()
        D = D[D.sig != 0]
        n = len(D); cuts = [D.index[0], D.index[int(n * .5)], D.index[int(n * .75)], D.index[-1] + pd.Timedelta("1h")]
        res = {}
        for i, per in enumerate(("disc", "val", "final")):
            g = D[(D.index >= cuts[i]) & (D.index < cuts[i + 1])]
            gross = g.sig * g.fwd
            res[per] = dict(dstat(gross - COST[tgt], pd.Series(g.index)), gross_bp=round(float(gross.mean()) * 1e4, 2), hit=round(float((gross > 0).mean()), 3),
                            start=str(g.index[0])[:10])
            bt.log_attempt(PLAN, f"E171 {name}", per, res[per])
        f, v, d = res["final"], res["val"], res["disc"]
        res["PASS"] = bool((f["avg_bp"] or -1) > 0 and (f["t"] or 0) >= 2 and (v["avg_bp"] or -1) > 0 and (d["avg_bp"] or -1) > 0)
        res["gross_all_positive"] = all((res[p]["gross_bp"] or -1) > 0 for p in ("disc", "val", "final"))
        out[name] = dict(rule=f"{lead} -> {tgt} {'same' if sgn > 0 else 'opposite'}", **res)
        print(name, out[name]["rule"], *[f"{p}({res[p]['start']}): n{res[p]['n']} gross{res[p]['gross_bp']} net{res[p]['avg_bp']} t{res[p]['t']} hit{res[p]['hit']}" for p in ("disc", "val", "final")], "PASS" if res["PASS"] else "")
    Path(__file__).resolve().parents[1].joinpath("results", "E171_leadlag.json").write_text(json.dumps(out, indent=1))


if __name__ == "__main__":
    main(sys.argv[1], sys.argv[2])
