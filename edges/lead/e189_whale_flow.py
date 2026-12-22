"""E189 minute order flow: whale bursts, stop hunts, distribution (plan edges/plans/E189_whale_flow.md).
Usage: python -m edges.lead.e189_whale_flow <dir with Binance 1m zips> [parts, default ABCD]"""
import io, json, sys, zipfile
from pathlib import Path
import lightgbm as lgb
import numpy as np, pandas as pd
from edges.lib import bt
from edges.lead.e168_abs_bigmove import build
from edges.lead.e173_e168_clean import contiguous, day_t, declump
from edges.memory.bigmove import FEATS, P

PLAN = "27cccc5ba964d80cd066b6a6a1e86336"
ROOT = Path(__file__).resolve().parents[1]
DAY = 1440
COST = {"BTCUSDT": 10.0, "XAUUSDT": .20, "XAGUSDT": .03}


def load(d, sym):
    pk = Path(d) / f"{sym}.parquet"
    if pk.exists():
        return pd.read_parquet(pk)
    out = []
    for p in sorted(Path(d).glob(f"{sym}-1m-*.zip")):
        raw = zipfile.ZipFile(p).read(p.name[:-4] + ".csv")
        x = pd.read_csv(io.BytesIO(raw), header=0 if raw[:4] == b"open" else None, usecols=[0, 1, 2, 3, 4, 7, 8, 10])
        x.columns = ["t", "o", "h", "l", "c", "qv", "n", "tb"]; out.append(x.astype(float))
    x = pd.concat(out); x.index = pd.to_datetime(x.pop("t").astype("int64"), unit="ms", utc=True)
    x = x[~x.index.duplicated()].sort_index()
    x = x.reindex(pd.date_range(x.index[0], x.index[-1], freq="1min"))     # gaps: price carried, volume 0
    x["c"] = x.c.ffill()
    for k in "ohl":
        x[k] = x[k].fillna(x.c)
    x = x.fillna(0.0); x.to_parquet(pk)
    return x


def base(x):
    """minute features, all known at the close of the minute"""
    z = pd.DataFrame(index=x.index)
    z["v5"] = x.qv.rolling(5).sum(); z["r5"] = x.c / x.c.shift(5) - 1
    z["med5"] = z.v5.shift(5).rolling(DAY, min_periods=DAY // 2).median()
    z["sd5"] = z.r5.shift(5).rolling(DAY, min_periods=DAY // 2).std()
    z["buy5"] = x.tb.rolling(5).sum() / z.v5
    ts = z.v5 / x.n.rolling(5).sum(); z["ts"] = ts / ts.shift(5).rolling(DAY, min_periods=DAY // 2).median()
    z["org"] = x.c.shift(5)
    z["hi24"] = x.h.rolling(DAY).max().shift(15); z["lo24"] = x.l.rolling(DAY).min().shift(15)
    z["hi15"] = x.h.rolling(15).max(); z["lo15"] = x.l.rolling(15).min()
    z["v15"] = x.qv.rolling(15).sum(); z["med15"] = z.v15.shift(15).rolling(DAY, min_periods=DAY // 2).median()
    z["v60"] = x.qv.rolling(60).sum(); z["med60"] = z.v60.shift(60).rolling(DAY, min_periods=DAY // 2).median()
    d = 2 * x.tb - x.qv
    z["imb60"] = d.rolling(60).sum() / z.v60
    z["imbsd"] = z.imb60.shift(60).rolling(20 * DAY, min_periods=5 * DAY).std()
    z["r60"] = x.c - x.c.shift(60)
    z["rg60"] = (x.h.rolling(60).max() - x.l.rolling(60).min()).shift(1).rolling(DAY, min_periods=DAY // 2).mean()
    z["H"] = x.h.rolling(DAY).max(); z["L"] = x.l.rolling(DAY).min(); z["pos"] = (x.c - z.L) / (z.H - z.L)
    z["cvd24"] = d.rolling(DAY).sum()
    return z


def first_in(mask, gap):
    i = np.flatnonzero(mask); keep, last = [], -10 ** 9
    for k in i:
        if k - last >= gap:
            keep.append(k); last = k
    return np.array(keep, int)


def bursts(z):
    return ((z.v5 >= 8 * z.med5) & (z.r5.abs() >= 3 * z.sd5) & (z.med5 > 0)).values


def signals(x, z):
    """rule -> (mask, side, stop price)"""
    c, up = x.c.values, np.sign(z.r5.values)
    b = bursts(z); own = np.where(up > 0, z.buy5, 1 - z.buy5)
    big = b & (z.ts.values >= 1.5) & (own >= .6)
    S = {"W1": (big, up, z.org.values), "W2": (b & ~big, up, z.org.values)}
    heavy = (z.v15 >= 3 * z.med15).values
    sh = heavy & (z.hi15 >= z.hi24 * 1.0005).values & (c < z.hi24.values)
    lg = heavy & (z.lo15 <= z.lo24 * .9995).values & (c > z.lo24.values)
    S["W3"] = (sh ^ lg, np.where(sh, -1., 1.), np.where(sh, z.hi15 * 1.0002, z.lo15 * .9998))
    s = np.sign(z.imb60.values)
    ab = (z.imb60.abs() >= 2 * z.imbsd).values & (z.v60 >= 2 * z.med60).values & (z.r60.values * s < .1 * z.rg60.values)
    S["W4"] = (ab, -s, c + s * 1.5 * z.rg60.values)
    edge = np.where(s > 0, z.pos >= .75, z.pos <= .25)
    S["W5"] = (ab & edge, -s, c + s * 1.5 * z.rg60.values)
    H1, L1 = z.H.shift(1).values, z.L.shift(1).values
    nh, nl = (x.h.values > H1) & (z.cvd24.values < 0), (x.l.values < L1) & (z.cvd24.values > 0)
    d = np.where(nh, -1., 1.); S["W6"] = (nh ^ nl, d, c - d * 1.5 * z.rg60.values)
    return S


def trade(x, sig, hold, cost):
    m, d, stop = sig; O, H, L, C = (x[k].values for k in "ohlc"); T = x.index; out = []; free = 0
    for i in np.flatnonzero(m):
        if i < free or i + 1 + hold >= len(C):
            continue
        e, s, sd = O[i + 1], stop[i], d[i]
        if not np.isfinite(s) or (e - s) * sd <= 0 or sd == 0:
            continue
        a, b = i + 1, i + 1 + hold
        hit = np.flatnonzero(L[a:b] <= s) if sd > 0 else np.flatnonzero(H[a:b] >= s)
        if len(hit):
            k = a + hit[0]; q = (min(s, O[k]) if sd > 0 else max(s, O[k])) if k > a else s
        else:
            k = b - 1; q = C[k]
        out.append((T[a], (q - e) * sd / e, cost / e, abs(e - s) / e, sd)); free = k + 1
    t = pd.DataFrame(out, columns=["time", "gross", "cost", "risk", "side"]); t["net"] = t.gross - t.cost
    return t


def st(t):
    if len(t) < 3:
        return dict(n=len(t))
    s = t.assign(net=t.gross - .001)
    return dict(n=len(t), bp=round(t.net.mean() * 1e4, 2), t=round(float(bt.tstat_weekly(t)), 2), win=round((t.net > 0).mean(), 3), gross=round(t.gross.mean() * 1e4, 2),
                stress=round(s.net.mean() * 1e4, 2), R=round((t.net / t.risk).mean(), 3))


def periods(t, a, b):
    y = t.time.dt.year
    return dict(disc=st(t[y < a]), val=st(t[(y >= a) & (y < b)]), final=st(t[y >= b]))


def ok(p):
    return bool(all(p[k].get("bp", -1) > 0 for k in p) and p["val"].get("t", 0) >= 2 and p["final"].get("t", 0) >= 2)


def m15(x):
    f = x.resample("15min").agg(dict(o="first", h="max", l="min", c="last"))
    return f[(f.h > f.l) | (f.o != f.c)]


def flow15(x):
    """flow features at each 15m close, indexed by bar open like the candle frame"""
    q = x.resample("15min").agg(dict(h="max", l="min", c="last", qv="sum", n="sum", tb="sum")); d = 2 * q.tb - q.qv; Z = {}
    last5 = x.resample("5min").agg(dict(c="last", qv="sum", n="sum", tb="sum")); l5 = last5.iloc[2::3] if last5.index[0].minute % 15 == 0 else last5[last5.index.minute % 15 == 10]
    l5 = l5.copy(); l5.index = l5.index - pd.Timedelta("10min")
    r = q.c.pct_change(); sd = r.rolling(1920, min_periods=480).std()
    for w in (1, 4, 16):
        v, nn = q.qv.rolling(w).sum(), q.n.rolling(w).sum(); k = f"_{w}"
        Z["r" + k] = (q.c / q.c.shift(w) - 1) / (sd * np.sqrt(w)); Z["imb" + k] = d.rolling(w).sum() / v
        Z["vr" + k] = np.log(v / v.rolling(1920, min_periods=480).median()); s = v / nn; Z["ts" + k] = s / s.rolling(1920, min_periods=480).median()
        Z["imp" + k] = Z["r" + k] - 5 * Z["imb" + k]
    Z["imb_5m"] = 2 * l5.tb / l5.qv - 1; Z["vr_5m"] = np.log(l5.qv / l5.qv.rolling(1920, min_periods=480).median())
    Z["pos"] = (q.c - q.l.rolling(96).min()) / (q.h.rolling(96).max() - q.l.rolling(96).min())
    Z["rng"] = (q.h.rolling(16).max() / q.l.rolling(16).min() - 1) / (sd * 4)
    Z["cvd_d"] = d.rolling(96).sum() / q.qv.rolling(96).sum()
    Z["hr"] = pd.Series(q.index.hour + q.index.minute / 60, index=q.index); Z["wd"] = pd.Series(q.index.weekday, index=q.index)
    return pd.DataFrame(Z).replace([np.inf, -np.inf], np.nan)


PRICE = ["r_1", "r_4", "r_16", "pos", "rng", "hr", "wd"]


def part_c(x):
    F = flow15(x); q = x.resample("15min").agg(dict(o="first", c="last")); out = {}
    for hz, nm in ((4, "1h"), (16, "4h")):
        ret = q.c.shift(-hz) / q.o.shift(-1) - 1; good = F.notna().all(axis=1) & ret.notna()
        for fs, cols in (("flow", list(F)), ("price", PRICE)):
            tr = []; auc = []
            for y in range(2022, 2027):
                t0 = pd.Timestamp(f"{y}-01-01", tz="UTC"); a = F.index[good & (F.index < t0 - pd.Timedelta("4h15min"))]; b = F.index[good & (F.index.year == y)]
                k = int(len(a) * .8); m = lgb.LGBMClassifier(**P).fit(F.loc[a[:k], cols], ret[a[:k]] > 0)
                ph = m.predict_proba(F.loc[a[k + 17:], cols])[:, 1]; hi, lo = np.quantile(ph, .95), np.quantile(ph, .05)
                p = m.predict_proba(F.loc[b, cols])[:, 1]; auc.append(pd.DataFrame(dict(p=p, y=ret[b] > 0), index=b)); free = None
                for t, pp in zip(b, p):
                    if (pp >= hi or pp <= lo) and (free is None or t >= free):
                        s = 1 if pp >= hi else -1; e = q.o.get(t + pd.Timedelta("15min"))
                        tr.append((t + pd.Timedelta("15min"), s * ret[t], 10.0 / e, .005, s)); free = t + pd.Timedelta(minutes=15 * hz)
            t = pd.DataFrame(tr, columns=["time", "gross", "cost", "risk", "side"]); t["net"] = t.gross - t.cost
            A = pd.concat(auc); from sklearn.metrics import roc_auc_score
            y = t.time.dt.year; o = dict(val=st(t[y < 2024]), final=st(t[y >= 2024]), auc_val=round(roc_auc_score(A[A.index.year < 2024].y, A[A.index.year < 2024].p), 4),
                                         auc_final=round(roc_auc_score(A[A.index.year >= 2024].y, A[A.index.year >= 2024].p), 4), by_year={int(k): round(g.net.mean() * 1e4, 1) for k, g in t.groupby(y)})
            o["PASS"] = bool(o["val"]["bp"] > 0 and o["final"]["bp"] > 0 and o["val"]["t"] >= 2 and o["final"]["t"] >= 2)
            out[f"{fs} {nm}"] = o; bt.log_attempt(PLAN, f"E189-C {fs} {nm}", "final", o)
    return out


def episodes(f, y, fut):
    """big-move episodes: starts of windows whose next 4h is big, one per 8h; returns bar times (first big window)"""
    i = y.index[y == 1]; keep, last = [], None
    for t in i:
        if last is None or t - last >= pd.Timedelta("8h"):
            keep.append(t); last = t
    return pd.DatetimeIndex(keep)


def part_ad(x, z):
    f = m15(x); X, y, fut = build(f); FL = flow15(x).reindex(X.index)
    XX = X.join(FL.add_prefix("f_")); fc = FEATS + [c for c in XX if c.startswith("f_")]
    good = XX[fc].notna().all(axis=1) & y.notna() & contiguous(f).reindex(X.index).fillna(False)
    y4 = y[good]; n = len(y4); t1, t2 = y4.index[int(n * .5)], y4.index[int(n * .75)]; purge = pd.Timedelta("4h15min")
    # bursts: judged from the minute after
    O, H, L = x.o.values, x.h.values, x.l.values; bi = first_in(bursts(z), 240); bi = bi[bi + 241 < len(O)]
    past4 = (f.h.rolling(16).max() - f.l.rolling(16).min()) / f.c; bar = past4.rolling(1920, min_periods=960).quantile(.8)
    bt_ = x.index[bi]; need = bar.shift(1).reindex(bt_.floor("15min")).values
    rg = np.array([(H[i + 1:i + 241].max() - L[i + 1:i + 241].min()) / O[i + 1] for i in bi]); B = pd.DataFrame(dict(rg=rg, need=need, i=bi), index=bt_).dropna(); B["hit"] = B.rg >= B.need
    out = {}
    for name, tr_end, a, b in (("validation", t1, t1, t2), ("final", t2, t2, y4.index[-1])):
        tr = good & (X.index < tr_end - purge); ev = y4.index[(y4.index >= a) & (y4.index < b)]; base_ = float(y4[ev].mean()); R = dict(from_=str(a.date()), to=str(b.date()), base=round(base_, 3))
        al = {}
        for nm, cols in (("E173", FEATS), ("flow", fc)):
            m = lgb.LGBMClassifier(**P).fit(XX.loc[tr, cols], y[tr]); cut = np.quantile(m.predict_proba(XX.loc[tr, cols])[:, 1], .95)
            p = pd.Series(m.predict_proba(XX.loc[ev, cols])[:, 1], index=ev); al[nm] = declump(p.index[p >= cut]); h = y4[al[nm]]
            R[nm] = dict(alerts=len(h), precision=round(h.mean(), 3), day_t=day_t(h, base_))
        e = B[(B.index >= a) & (B.index < b)]; k = len(e)
        how = X.how[ev].map(y[tr].groupby(X.how[tr]).mean()).fillna(0); p4 = X.p4rank[ev]
        def same(s):
            v = s.sort_values(ascending=False).index; tn = v.as_unit("s").asi8; ch = np.empty(0, "int64")
            for t in tn:
                if len(ch) >= k: break
                if not len(ch) or np.abs(ch - t).min() >= 14400: ch = np.append(ch, t)
            return round(float(y4[pd.to_datetime(ch, unit="s", utc=True)].mean()), 3)
        # at the burst's own clock slots and right after a high-range 4h (what the last 4h alone would say)
        R["burst"] = dict(alerts=k, per_week=round(k / ((b - a).days / 7), 1), precision=round(e.hit.mean(), 3), day_t=day_t(e.hit, base_), sched=same(how), vol=same(p4), med_range_pct=round(e.rg.median() * 100, 2), all_med=round(float(fut[ev].median() * 100), 2))
        R["burst"]["PASS"] = bool(e.hit.mean() >= 2 * base_ and e.hit.mean() >= max(R["burst"]["sched"], R["burst"]["vol"]) + .05 and (R["burst"]["day_t"] or 0) >= 2)
        ep = episodes(f, y4[ev], fut); W = pd.Timedelta("8h"); quiet = X.p4rank.reindex(ep) < .5
        got = {k_: np.array([((s >= t) & (s < t + W)).any() for t in ep]) for k_, s in {**al, "burst": e.index}.items()}
        R["episodes"] = dict(n=len(ep), started_quiet=round(quiet.mean(), 3), **{f"caught_{k_}": round(v.mean(), 3) for k_, v in got.items()}, caught_E173_or_burst=round((got["E173"] | got["burst"]).mean(), 3),
                             caught_E173_when_quiet=round(got["E173"][quiet.values].mean(), 3), caught_burst_when_quiet=round(got["burst"][quiet.values].mean(), 3))
        out[name] = R; bt.log_attempt(PLAN, "E189-A/D", name, R)
    e = B[B.index >= pd.Timestamp("2025-01-01", tz="UTC")]; out["burst_left"] = dict(share_after_same_side_bigger=None)
    c = x.c.values; o = z.org.values; done, left = [], []
    for i in B.i.astype(int):
        s = np.sign(c[i] - o[i]); done.append(abs(c[i] / o[i] - 1)); left.append(((H[i + 1:i + 241].max() - c[i]) if s > 0 else (c[i] - L[i + 1:i + 241].min())) / c[i])
    out["burst_left"] = dict(n=len(done), med_move_before_alarm_pct=round(np.median(done) * 100, 2), med_best_further_pct=round(np.median(left) * 100, 2),
                             closed_4h_further=round(np.mean([np.sign(c[i] - o[i]) * (c[i + 240] - c[i]) > 0 for i in B.i.astype(int)]), 3))
    return out


def main(d, parts="ABCD"):
    x = load(d, "BTCUSDT"); z = base(x); out = dict(rows=len(x), end=str(x.index[-1]))
    if "A" in parts or "D" in parts:
        out["A_D"] = part_ad(x, z); show(out["A_D"])
    if "B" in parts:
        S = signals(x, z); R = {}
        for w, sg in S.items():
            for h in (60, 240):
                p = periods(trade(x, sg, h, COST["BTCUSDT"]), 2023, 2025); p["PASS"] = ok({k: p[k] for k in ("disc", "val", "final")}); R[f"{w} {h // 60}h"] = p; bt.log_attempt(PLAN, f"E189-B {w} {h}", "all", p)
        out["B"] = R; show(R)
        for s in ("XAUUSDT", "XAGUSDT"):
            m = load(d, s); G = signals(m, base(m)); out["B_" + s] = {f"{w} {h // 60}h": st(trade(m, g, h, COST[s])) for w, g in G.items() for h in (60, 240)}; print(s); show(out["B_" + s])
    if "C" in parts:
        out["C"] = part_c(x); show(out["C"])
    jf = ROOT / "results" / "E189_whale_flow.json"; old = json.loads(jf.read_text()) if jf.exists() else {}
    jf.write_text(json.dumps({**old, **out}, indent=1, default=float))


def show(r):
    for k, v in r.items():
        print(k); [print("   ", a, json.dumps(b, default=float)) for a, b in v.items()] if isinstance(v, dict) and any(isinstance(b, dict) for b in v.values()) else print("   ", json.dumps(v, default=float))
    sys.stdout.flush()


if __name__ == "__main__":
    main(*sys.argv[1:3])
