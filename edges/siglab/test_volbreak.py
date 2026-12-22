import pandas as pd
from edges.siglab import volbreak as v

T = pd.Timestamp("2026-12-22 00:00", tz="UTC")


def frame(last, vol):
    c = [100 + (i % 2) for i in range(49)] + [last]
    x = pd.DataFrame(dict(o=c, h=[k + 1 for k in c], l=[k - 1 for k in c], c=c, v=[10.0] * 49 + [vol]), index=pd.date_range(T, periods=50, freq="1h"))
    return x, int((x.index[-1] + pd.Timedelta("1h")).timestamp() * 1000)


def test_needs_break_and_volume():
    x, end = frame(104, 30.0)
    s = v.detect(x, end + 60_000)
    assert s["side"] == "buy" and s["stop"] == 99 and s["targets"] == [114] and "3.0x" in s["why"]
    assert v.detect(x, end + 50 * 60_000) is None
    assert v.detect(*[frame(104, 12.0)[0], end]) is None and v.detect(frame(101, 30.0)[0], end) is None
    assert v.detect(frame(96, 30.0)[0], end)["side"] == "sell"


def test_same_rule_as_backtest():
    import numpy as np
    from edges.lead import e183_volume_accum_dist as e
    x = e.clean(e.yahoo("GC")).iloc[-1500:]
    sig = e.signals(x)["A2"][0]
    for i in list(np.flatnonzero(sig)[-10:]) + [900, 901, 902]:
        if i >= 100:
            w = x.iloc[i - 99:i + 1]
            s = v.detect(w, int((w.index[-1] + pd.Timedelta("1h")).timestamp() * 1000))
            assert (0 if s is None else (1 if s["side"] == "buy" else -1)) == sig[i]
