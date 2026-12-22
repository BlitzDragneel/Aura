import numpy as np, pandas as pd
from edges.observer import whales as w


def tape(burst=True):
    ix = pd.date_range("2026-12-21 00:00", periods=2000, freq="1min", tz="UTC"); g = np.random.default_rng(1); c = 45000 + np.cumsum(g.normal(0, 5, 2000)); q = np.full(2000, 2e6)
    if burst:
        c[1700:] += 500; q[1700:1705] = 6e7
    return pd.DataFrame(dict(o=c, h=c + 3, l=c - 3, c=c, qv=q), index=ix)


def test_burst_logged_once_live_only_and_scored(tmp_path):
    x = tape(); t = x.index[1700]; get = lambda c, inst, end: x if "BTC" in inst else tape(False)
    assert not w.main(tmp_path, t, get)                                        # that minute has not closed yet
    J = w.main(tmp_path, t + pd.Timedelta("9min"), get); assert len(J) == 1 and J[0]["side"] == 1 and "big" not in J[0]
    assert len(w.main(tmp_path, t + pd.Timedelta("24min"), get)) == 1          # not twice
    other = tmp_path / "late"; other.mkdir(); assert not w.main(other, t + pd.Timedelta("3h"), get)      # never filled in afterwards
    (tmp_path / "memory").mkdir(); b = pd.concat([tape(), tape().set_index(tape().index + pd.Timedelta(minutes=2000))]).resample("15min").agg(dict(o="first", h="max", l="min", c="last"))
    b.rename_axis("t").reset_index().to_csv(tmp_path / "memory/BTCUSD_bars.csv", index=False)
    J = w.main(tmp_path, t + pd.Timedelta("5h"), get); assert "big" in J[0] and J[0]["range4h_pct"] > 0
