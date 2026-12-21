"""E180 index intraday momentum (plan edges/plans/E180_index_intraday_momentum.md).
Usage: python -m edges.lead.e180_index_intraday_momentum <topstepx_repo_dir> <bot_state_memory_dir>"""
import json, sys
from pathlib import Path
import numpy as np, pandas as pd
from edges.lib import bt
from edges.lead.e179_index_pdh_sweep import hourly_A, hourly_B

PLAN = "93065b6e19cb3f37e3231448866007eb"
COST = dict(NAS100=2.5, US30=3.0)


def rows(f, sym):
    o = f.o
    days = sorted({d for d in f.index.normalize() if d.weekday() < 5})
    out = []
    for i in range(1, len(days)):
        p, d = days[i - 1], days[i]
        if (d - p).days > 4:
            continue
        need = [p + pd.Timedelta("16h")] + [d + pd.Timedelta(f"{h}h") for h in (10, 11, 12, 13, 14, 15, 16)]
        if not all(t in o.index for t in need):
            continue
        g = lambda t: float(o[t])
        P16, T10, T14, T15, T16 = g(need[0]), g(need[1]), g(need[5]), g(need[6]), g(need[7])
        last = T16 - T15
        out.append(dict(day=str(d.date()), s1=np.sign(T10 - P16), s2=np.sign(T15 - T14), last_pts=last, px=T15))
    r = pd.DataFrame(out)
    r["cost_bp"] = COST[sym] / r.px * 1e4
    r["last_bp"] = r.last_pts / r.px * 1e4
    return r


def st(x):
    x = x.dropna()
    return dict(n=len(x), mean_bp=round(float(x.mean()), 2), win=round(float((x > 0).mean()), 3),
                t=round(float(x.mean() / x.std(ddof=1) * np.sqrt(len(x))), 2)) if len(x) > 2 else dict(n=len(x))


def run(srcA, memB):
    res = {}
    for sym, fA in (("NAS100", "NQ/NQ_1h_20250321_20260415.csv"), ("US30", "YM/YM_1h_20250321_20260415.csv")):
        A = rows(hourly_A(Path(srcA) / fA), sym); B = rows(hourly_B(Path(memB) / f"{sym}_bars.csv"), sym)
        per = dict(discovery=A[A.day <= "2025-10-31"], validation=A[A.day >= "2025-11-01"],
                   final=B[(B.day >= "2026-09-09") & (B.day <= "2026-12-18")])
        r = {}
        for k, d in per.items():
            r[k] = {}
            for s in ("s1", "s2"):
                sd = d[d[s] != 0]
                r[k][s] = st(sd[s] * sd.last_bp - sd.cost_bp)
                r[k][s + "_opposite"] = st(-sd[s] * sd.last_bp - sd.cost_bp)
            r[k]["always_long"] = st(d.last_bp - d.cost_bp)
            bt.log_attempt(PLAN, f"E180 {sym}", k, r[k])
        ch = max(("s1", "s2"), key=lambda s: r["discovery"][s]["mean_bp"])
        vf = pd.concat([per["validation"], per["final"]]); vf = vf[vf[ch] != 0]
        r["chosen"] = ch
        r["val_final"] = st(vf[ch] * vf.last_bp - vf.cost_bp)
        ok = lambda s: s["n"] >= 20 and s["mean_bp"] > 0 and s["t"] >= 1.5
        r["PASS"] = bool(all(ok(r[k][ch]) and r[k][ch]["mean_bp"] > r[k]["always_long"]["mean_bp"] for k in ("validation", "final"))
                         and r["val_final"]["t"] >= 2)
        res[sym] = r
    return res


if __name__ == "__main__":
    r = run(sys.argv[1], sys.argv[2])
    Path(__file__).resolve().parents[1].joinpath("results", "E180_index_intraday_momentum.json").write_text(json.dumps(r, indent=1))
    for s, x in r.items():
        print(s, "chosen", x["chosen"], "PASS" if x["PASS"] else "FAIL", "val+final", x["val_final"])
        for k in ("discovery", "validation", "final"):
            print("  ", k, {q: x[k][q] for q in ("s1", "s2", "always_long")})
