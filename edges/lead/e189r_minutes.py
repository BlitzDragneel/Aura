"""E189-R2: E189's bursts and 15m model re-scored on minute data under Astra's audit rules (plan edges/plans/E189R2_minutes.md).
Usage: python -m edges.lead.e189r_minutes <dir for Binance BTCUSDT 1m zips>   (missing files are downloaded, public data, no key)"""
import concurrent.futures as cf, json, sys
from pathlib import Path
import numpy as np, pandas as pd
from edges.lib import bt
from edges.lead import e189_whale_flow as e
from edges.lead.e168_abs_bigmove import W, build
from edges.lead.e173_e168_clean import contiguous
from edges.lead.e189r_episode_timing import shares
from edges.memory.bigmove import FEATS

ROOT = Path(__file__).resolve().parents[1]
PLAN = "3e5bd53f470a3824ca58662a70d4efb9"
ROWS, END = 3667680, "2026-12-21 23:59:00+00:00"
MIN = pd.Timedelta("1min")


def fetch(d):
    import httpx
    d = Path(d); d.mkdir(parents=True, exist_ok=True); base = "https://data.binance.vision/data/futures/um"
    want = [("monthly", f"{m:%Y-%m}") for m in pd.period_range("2020-01", "2026-11", freq="M").to_timestamp()]
    want += [("daily", f"{x:%Y-%m-%d}") for x in pd.date_range("2026-12-01", "2026-12-21")]
    def get(w):
        n = f"BTCUSDT-1m-{w[1]}.zip"; f = d / n
        if not f.exists():
            r = httpx.get(f"{base}/{w[0]}/klines/BTCUSDT/1m/{n}", timeout=120, follow_redirects=True); r.raise_for_status(); f.write_bytes(r.content)
    with cf.ThreadPoolExecutor(8) as ex:
        list(ex.map(get, want))


def dirty15(x):
    """15m rows (by bar open) with a synthetic minute in the last 96 bars or in the next 4h15m; also rows with a missing minute"""
    syn = ((x.n == 0) & (x.qv == 0)).astype(int); q = syn.resample("15min").sum() + (15 - syn.resample("15min").count())
    back = q.rolling(96, min_periods=1).sum(); fwd = q[::-1].rolling(17, min_periods=1).sum()[::-1].shift(-1).fillna(0)
    return (back + fwd) > 0, int(syn.sum())


def strict_part_c(x):
    bad, n = dirty15(x); plain = e.flow15
    def masked(z):
        F = plain(z); i = F.index
        nxt = pd.DatetimeIndex([pd.Timestamp(f"{y + 1}-01-01", tz="UTC") for y in i.year])
        cross = i + pd.Timedelta("4h15min") > nxt          # the longest label would end in the next year
        F[bad.reindex(i).fillna(True).values | cross] = np.nan
        return F
    log = bt.log_attempt
    e.flow15 = masked; bt.log_attempt = lambda p, name, period, s: log(PLAN, name.replace("E189-C", "E189-R2 C"), period, s)
    try:
        return e.part_c(x), dict(synthetic_minutes=n, rows_dropped=int(bad.sum()), rows=len(bad))
    finally:
        e.flow15 = plain; bt.log_attempt = log


def anatomy(x, i, need, n=240):
    """x arrays; i = first minute after the episode bar closes"""
    h, l = x["h"][i:i + n], x["l"][i:i + n]
    hi, lo = np.maximum.accumulate(h), np.minimum.accumulate(l); k = np.flatnonzero(hi - lo >= need * (1 - 1e-9))
    if len(h) < n or not len(k):
        return None
    k = int(k[0]); a, b = int(np.argmax(h[:k + 1])), int(np.argmin(l[:k + 1])); up = b < a or (a == b and x["c"][i + a] >= x["o"][i + a])
    start = lo[k] if up else hi[k]; far = h[b if up else a:].max() if up else l[a:].min()
    return dict(onset=i + (b if up else a), done=i + k, end=i + n, up=bool(up), total=float(abs(far - start)))


def judge(x, m, j):
    """j = minute at whose close the burst is known; entry at the open of minute j + 1"""
    k = j + 1; kind = "before" if k <= m["onset"] else "during" if k <= m["done"] else "after"; left = 0.0
    if k < m["end"]:
        left = max(0.0, (x["h"][k:m["end"]].max() - x["o"][k]) if m["up"] else (x["o"][k] - x["l"][k:m["end"]].min())) / m["total"]
    return kind, left, k - m["onset"]


def score(x, eps, b):
    out = []
    for i0, m in eps:                       # i0 = minute position of the episode bar's open; E189 counted [i0, i0 + 8h)
        j = np.searchsorted(b, i0); out.append(judge(x, m, int(b[j])) if j < len(b) and b[j] < i0 + 480 else (None, np.nan, np.nan))
    return pd.DataFrame(out, columns=["kind", "left", "lag"])


def bursts(x):
    f = e.m15(x); X, y, fut = build(f); FL = e.flow15(x).reindex(X.index); XX = X.join(FL.add_prefix("f_"))
    fc = FEATS + [c for c in XX if c.startswith("f_")]
    good = XX[fc].notna().all(axis=1) & y.notna() & contiguous(f).reindex(X.index).fillna(False); y4 = y[good]; n = len(y4)
    t1, t2 = y4.index[int(n * .5)], y4.index[int(n * .75)]; q80 = ((f.h.rolling(16).max() - f.l.rolling(16).min()) / f.c).rolling(W, min_periods=W // 2).quantile(.8)
    bi = e.first_in(e.bursts(e.base(x)), 240); A = {k: x[k].values for k in "ohlc"}; pos = lambda t: int((t - x.index[0]) / MIN); res = {}
    for name, a, b in (("validation", t1, t2), ("final", t2, y4.index[-1])):
        pa, pb = pos(a), pos(b); last = pb - 255; ev = y4[(y4.index >= a) & (y4.index < b)]
        ep = [t for t in e.episodes(f, ev, fut) if pos(t) <= last]; eps = [(pos(t), anatomy(A, pos(t) + 15, float(q80[t] * f.c[t]))) for t in ep]
        bad = sum(m is None for _, m in eps); eps = [z for z in eps if z[1]]; bb = bi[(bi >= pa) & (bi <= last)]
        o = dict(from_=str(a), to=str(b), bursts=len(bb), no_anatomy=bad, **shares(score(A, eps, bb))); rng = np.random.default_rng(189); wk = 7 * 1440; nw = (pb - pa) // wk; C = []
        for _ in range(500):
            s = bb + wk * int(rng.integers(1, nw)); s = np.sort(np.where(s >= pa + wk * nw, s - wk * nw, s)); C.append(shares(score(A, eps, s)))
        c = pd.DataFrame(C); o["chance"] = {k: [round(float(c[k].mean()), 3), round(float(c[k].quantile(.95)), 3)] for k in ("present", "before", "during", "after", "warned")}
        o["warned_beats_chance"] = bool(o["warned"] > o["chance"]["warned"][1]); res[name] = o; bt.log_attempt(PLAN, "E189-R2 burst timing", name, o); print(name, json.dumps(o), flush=True)
    return res


def main(d, check=True):
    if check:
        fetch(d)
    x = e.load(d, "BTCUSDT")
    if check:
        assert (len(x), str(x.index[-1])) == (ROWS, END), f"not E189's data: {len(x)} rows to {x.index[-1]}"
    out = dict(rows=len(x), end=str(x.index[-1]), bursts=bursts(x)); C, g = strict_part_c(x); out.update(gaps=g, C=C)
    print(json.dumps(dict(gaps=g, C=C), indent=1)); return out


if __name__ == "__main__":
    (ROOT / "results" / "E189R2_minutes.json").write_text(json.dumps(main(sys.argv[1]), indent=1))
