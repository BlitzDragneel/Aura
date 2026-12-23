import numpy as np, pandas as pd
from edges.lead import e189r_episode_timing as m


def bars(c):
    ix = pd.date_range("2026-01-01", periods=len(c), freq="15min", tz="UTC"); c = np.array(c, float); o = np.r_[c[0], c[:-1]]
    return pd.DataFrame(dict(o=o, h=np.maximum(o, c), l=np.minimum(o, c), c=c), index=ix)


def test_up_move_timing():
    # bar 0 = episode bar; flat, dips to 99 at bar 4, climbs to 109 by bar 14, then flat
    f = bars([100, 100, 100, 100, 99, 100, 101, 102, 103, 104, 105, 106, 107, 108, 109, 109, 109, 109, 109, 109])
    a = m.anatomy(f, f.index[0], 5.0)
    assert (a["onset"], a["done"], a["up"], a["total"]) == (4, 9, True, 10.0)
    k = lambda i: m.judge(f, a, f.index[i])
    assert k(3)[0] == "before" and k(4)[0] == "during" and k(8)[0] == "during" and k(9)[0] == "after"
    assert abs(k(3)[1] - .9) < 1e-9 and k(9)[2] == 90 and k(16)[1:2] == (0.0,)


def test_down_move_and_miss():
    f = bars([100, 100, 101, 100, 98, 96, 94, 92, 90] + [90] * 12)
    a = m.anatomy(f, f.index[0], 5.0)
    assert not a["up"] and a["onset"] == 2 and a["done"] == 5 and a["total"] == 11.0
    r = m.score(f, [(f.index[0], a)], pd.DatetimeIndex([f.index[0] + pd.Timedelta("8h")]))
    assert r.kind.isna().all()


def test_minute_gaps_and_order():
    from edges.lead import e189r_minutes as q
    ix = pd.date_range("2026-01-01", periods=15 * 300, freq="1min", tz="UTC")
    x = pd.DataFrame(dict(o=1.0, h=1.0, l=1.0, c=1.0, qv=5.0, n=3.0, tb=2.0), index=ix); g = 15 * 150 + 4
    x.iloc[g, 4:] = 0.0                                      # one synthetic minute, inside 15m bar 150
    bad, n = q.dirty15(x)
    assert n == 1 and list(np.flatnonzero(bad.values)) == list(range(133, 246))      # 17 bars before it, itself, 95 after
    c = np.r_[np.full(10, 100.0), 99.0, np.linspace(99.5, 110, 50), np.full(240, 110.0)]; o = np.r_[100.0, c[:-1]]
    A = dict(o=o, h=np.maximum(o, c), l=np.minimum(o, c), c=c); m = q.anatomy(A, 0, 5.0)
    assert m["up"] and m["onset"] == 10 and m["total"] == 11.0
    assert [q.judge(A, m, j)[0] for j in (9, 10, m["done"] - 1, m["done"])] == ["before", "during", "during", "after"]
