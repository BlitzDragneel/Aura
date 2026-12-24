"""E199 cost of a late entry or exit on the live dip signal (plan edges/plans/E199_late_entry.md). Usage: python -m edges.lead.e199_late_entry <daily csv dir>"""
import json, sys
import numpy as np, pandas as pd
from edges.lead import e193_index_dip_daily as d


def main(z):
    x = d.load(z, "NDX"); T = d.run(x, d.rules(x)["D3"], stop=3.); T = T[T.year > 2004].reset_index(drop=True); ix = x.index; O, H, L, C, A = (x[k].values for k in ("o", "h", "l", "c", "atr")); R = []
    for _, t in T.iterrows():
        i = ix.get_loc(t.time); k = i + int(t.bars); stop = C[i] - 3 * A[i]; hit = L[k] <= stop; px = min(O[k], stop) if hit else C[k]; fee = d.COST + d.FIN * t.days
        assert abs(px / C[i] - 1 - t.gross) < 1e-9
        gone = O[i + 1] <= stop                                      # opened under the stop: a late buyer would not enter
        R.append(dict(year=t.year, time=t.time, close=px / C[i] - 1 - fee, next_open=0. if gone else px / O[i + 1] - 1 - fee, next_close=0. if k == i + 1 else px / C[i + 1] - 1 - fee,
                      exit_next_open=(px if hit or k + 1 >= len(C) else O[k + 1]) / C[i] - 1 - fee, overnight=O[i + 1] / C[i] - 1))
    R = pd.DataFrame(R); out = {}
    for n, q in (("2005-15", R[R.year <= 2015]), ("2016-26", R[R.year > 2015])):
        out[n] = {"n": len(q)}
        for c in ("close", "next_open", "next_close", "exit_next_open"):
            v = d.st(q.assign(net=q[c], gross=q[c], days=0)); out[n][c] = dict(bp=v["bp"], t=v["t"], win=v["win"])
        out[n]["overnight_bp"] = round(q.overnight.mean() * 1e4, 1); out[n]["open_equals_last_close"] = round(float((q.overnight.abs() < 1e-6).mean()), 2)
    out["next_open_still_fine"] = all(out[p]["next_open"]["bp"] >= .75 * out[p]["close"]["bp"] for p in ("2005-15", "2016-26"))
    q = pd.read_csv(d.ROOT / "data" / "yahoo_1h_NQ.csv", parse_dates=["t"]).dropna(subset=["c"]); ny = q.t.dt.tz_convert("America/New_York"); F = pd.Series(q.c.values, index=ny.dt.strftime("%Y-%m-%d %H")); F = F[~F.index.duplicated()]
    rows = []
    for _, t in T[T.time >= "2024-08-01"].iterrows():
        i = ix.get_loc(t.time); day, nxt, end = (str(v.date()) for v in (ix[i], ix[i + 1], ix[i + int(t.bars)])); sun = str((ix[i] + pd.Timedelta(days=2)).date()) if ix[i].weekday() == 4 else day
        k = [f"{day} 15", f"{day} 16", f"{sun} 18", f"{nxt} 09", f"{end} 16"]
        if all(a in F.index for a in k): e = F[k[4]]; rows.append([e / F[a] - 1 for a in k[:4]])
    r = np.array(rows) * 1e4; out["futures"] = dict(n=len(r), of=int((T.time >= "2024-08-01").sum()), **{a: round(v, 1) for a, v in zip(("at_1600", "at_1700", "at_1900", "next_1000"), r.mean(0))}, sd_1900_vs_1700=round((r[:, 2] - r[:, 1]).std(), 1))
    (d.ROOT / "results" / "E199_late_entry.json").write_text(json.dumps(out, indent=1, default=float)); print(json.dumps(out, indent=1, default=float))


if __name__ == "__main__":
    main(sys.argv[1])
