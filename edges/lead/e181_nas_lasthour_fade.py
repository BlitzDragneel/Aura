"""E181 NAS100 last-hour fade on fresh Yahoo 1h windows (plan edges/plans/E181_nas_lasthour_fade.md).
Usage: python -m edges.lead.e181_nas_lasthour_fade"""
import json
from pathlib import Path
import numpy as np, pandas as pd
from edges.lib import bt

PLAN = "af0689f22dd45f52c829d83c24826042"
ROOT = Path(__file__).resolve().parents[1]
COST = dict(NQ=2.5, YM=3.0)
W = dict(W1=("2024-07-31", "2025-03-20"), W2=("2026-04-16", "2026-09-08"))


def rows(k):
    f = pd.read_csv(ROOT / "data" / f"yahoo_1h_{k}.csv", parse_dates=["t"])
    f.index = pd.DatetimeIndex(f.t).tz_convert("America/New_York")
    f = f[f.index.minute == 0]
    o = f.o[~f.index.duplicated()]
    out = []
    for d in sorted({x for x in o.index.normalize() if x.weekday() < 5}):
        ts = [d + pd.Timedelta(f"{h}h") for h in (14, 15, 16)]
        if not all(t in o.index for t in ts):
            continue
        a, b, c = (float(o[t]) for t in ts)
        if b == a:
            continue
        side = -np.sign(b - a)
        out.append(dict(day=str(d.date()), net_bp=(side * (c - b) - COST[k]) / b * 1e4))
    return pd.DataFrame(out)


def st(x):
    return dict(n=len(x), mean_bp=round(float(x.mean()), 2), win=round(float((x > 0).mean()), 3),
                t=round(float(x.mean() / x.std(ddof=1) * np.sqrt(len(x))), 2)) if len(x) > 2 else dict(n=len(x))


if __name__ == "__main__":
    res = {}
    for k, name in (("NQ", "NAS100"), ("YM", "US30")):
        r = rows(k); out = {}
        sel = []
        for w, (a, b) in W.items():
            x = r[(r.day >= a) & (r.day <= b)].net_bp; sel.append(x)
            out[w] = st(x); bt.log_attempt(PLAN, f"E181 {name}", w, out[w])
        out["W1+W2"] = st(pd.concat(sel))
        res[name] = out
    n = res["NAS100"]
    res["PASS"] = bool(n["W1"]["mean_bp"] > 0 and n["W2"]["mean_bp"] > 0 and n["W1+W2"]["n"] >= 150
                       and n["W1+W2"]["mean_bp"] > 0 and n["W1+W2"]["t"] >= 2)
    (ROOT / "results" / "E181_nas_lasthour_fade.json").write_text(json.dumps(res, indent=1))
    print(json.dumps(res, indent=1))
