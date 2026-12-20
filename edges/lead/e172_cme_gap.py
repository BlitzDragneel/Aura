"""E172 BTC CME gap fill (plan edges/plans/E172_cme_gap.md). Usage: python -m edges.lead.e172_cme_gap <state_dir>"""
import json, sys
from pathlib import Path
import numpy as np, pandas as pd
from edges.lib import bt
from edges.lead.e168_abs_bigmove import frame

PLAN = "23c366c9b217bffa024e5f63fbcc532d"
COST = 0.0014
PER = [("disc", "2022-07-01", "2024-07-01"), ("val", "2024-07-01", "2025-07-01"), ("final", "2025-07-01", "2027-01-01")]


def run(state):
    F = frame("BTCUSD", state)
    o, h, l, c = F.o, F.h, F.l, F.c
    rng = np.random.default_rng(11)
    rows = []
    fridays = pd.date_range("2022-06-03", F.index[-1].date(), freq="W-FRI")
    for fr in fridays:
        t_close = pd.Timestamp(f"{fr.date()} 16:00", tz="America/Chicago").tz_convert("UTC")
        t_open = pd.Timestamp(f"{(fr + pd.Timedelta(days=2)).date()} 17:00", tz="America/Chicago").tz_convert("UTC")
        bc = t_close - pd.Timedelta("15min")
        if bc not in F.index or t_open not in F.index:
            continue
        pc, pe = float(c[bc]), float(o[t_open])
        gap = (pe - pc) / pc
        j = F.index.get_loc(t_open)
        P = F.iloc[j:j + 4 * 24 * 7]
        if len(P) < 4 * 72:
            continue
        d = -np.sign(gap)                       # fade
        dist = abs(pe - pc)
        def touch(level, n):
            seg = P.iloc[:n]
            return bool(((seg.l <= level) & (seg.h >= level)).any() or (seg.l <= level).any() and (seg.h >= level).any())
        def bracket(tp, sl, n):
            for k in range(min(n, len(P))):
                hi, lo = P.h.iloc[k], P.l.iloc[k]
                if (d == 1 and lo <= sl) or (d == -1 and hi >= sl):
                    return d * (sl - pe) / pe
                if (d == 1 and hi >= tp) or (d == -1 and lo <= tp):
                    return d * (tp - pe) / pe
            return d * (P.c.iloc[min(n, len(P)) - 1] - pe) / pe
        fake = pe + rng.choice([-1, 1]) * dist
        rows.append(dict(time=t_open, gap_pct=round(gap * 100, 3),
                         fill24=touch(pc, 96), fill72=touch(pc, 288), fill7d=touch(pc, len(P)),
                         fake24=touch(fake, 96), fake72=touch(fake, 288), fake7d=touch(fake, len(P)),
                         G1=bracket(pc, pe - d * dist, 288), G2=d * (P.c.iloc[95] - pe) / pe,
                         G3=bracket(pe + d * dist / 2, pe - d * dist, 288)))
    T = pd.DataFrame(rows)
    big = T[T.gap_pct.abs() >= 1.0].copy()
    out = dict(weekends=len(T), gaps_ge_1pct=len(big))
    for per, a, b in PER:
        g = big[(big.time >= a) & (big.time < b)]
        r = dict(n=len(g), fill24=round(g.fill24.mean(), 3), fake24=round(g.fake24.mean(), 3), fill72=round(g.fill72.mean(), 3),
                 fake72=round(g.fake72.mean(), 3), fill7d=round(g.fill7d.mean(), 3), fake7d=round(g.fake7d.mean(), 3))
        for rule in ("G1", "G2", "G3"):
            x = g[rule] - COST
            st = dict(avg_bp=round(float(x.mean()) * 1e4, 1), gross_bp=round(float(g[rule].mean()) * 1e4, 1),
                      t=round(float(x.mean() / x.std(ddof=1) * np.sqrt(len(x))), 2) if len(x) > 2 else None, win=round(float((x > 0).mean()), 3))
            r[rule] = st
            bt.log_attempt(PLAN, f"E172 {rule}", per, dict(n=len(g), **st))
        out[per] = r
    for rule in ("G1", "G2", "G3"):
        f, v, d_ = out["final"][rule], out["val"][rule], out["disc"][rule]
        out[f"{rule}_PASS"] = bool(f["avg_bp"] > 0 and (f["t"] or 0) >= 2 and v["avg_bp"] > 0 and d_["avg_bp"] > 0)
    Path(__file__).resolve().parents[1].joinpath("results", "E172_cme_gap.json").write_text(json.dumps(out, indent=1))
    print(json.dumps(out, indent=1))


if __name__ == "__main__":
    run(sys.argv[1])
