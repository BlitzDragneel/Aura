import numpy as np, pandas as pd
from edges.observer import daymap as d


def bars(days=20, slope=1.0, start="2026-11-02"):
    ix = pd.date_range(start, periods=days * 96, freq="15min", tz="UTC"); k = np.arange(len(ix)) % 96
    c = 50000 + slope * np.minimum(k, 95) * 10.0; o = np.where(k == 0, 50000.0, np.r_[50000, c[:-1]])
    return pd.DataFrame(dict(t=ix, o=o, h=np.maximum(o, c) + 5, l=np.minimum(o, c) - 5, c=c))


def test_map_scores_itself_without_peeking(tmp_path):
    (tmp_path / "memory").mkdir(); x = bars(); x.to_csv(tmp_path / "memory/BTCUSD_bars.csv", index=False)
    day = pd.Timestamp("2026-11-20", tz="UTC")
    J = d.main(tmp_path, day + pd.Timedelta("4h20min"))
    c = J["calls"]["BTCUSD|2026-11-20|0"]; assert c["side"] == 1 and "same" not in c and "TREND" not in str(c)
    assert not J["f0"]                                                       # only 0.16 of a normal day from the open
    J = d.main(tmp_path, day + pd.Timedelta("16h10min")); assert J["calls"]["BTCUSD|2026-11-20|3"]["p_trend"] > .5
    assert "BTCUSD|2026-11-20|1" not in J["calls"]                           # a missed checkpoint is never filled in later
    J = d.main(tmp_path, day + pd.Timedelta("24h20min")); assert J["calls"]["BTCUSD|2026-11-20|0"]["same"] == 1 and J["calls"]["BTCUSD|2026-11-20|0"]["trend"] == 1
    assert "What changes it" in (tmp_path / "bigpicture/DAYMAP.md").read_text() or "Too early" in (tmp_path / "bigpicture/DAYMAP.md").read_text()


def test_f0_stop_and_close():
    x = bars(1).set_index("t"); x["hr"] = x.index.hour
    p = {"status": "open", "side": 1, "open": 50000.0, "adr": 1000.0, "from": "2026-11-02 04:30:00+00:00"}
    r = d.f0_result("BTCUSD", x, p); assert r["why"] == "held to the close" and r["R"] > 0
    x.iloc[40, x.columns.get_loc("l")] = 49000
    r = d.f0_result("BTCUSD", x, p); assert r["exit"] == 50000 and r["R"] < -1


def test_reading_matches_research_code():
    from edges.lead import e183_volume_accum_dist as e
    from edges.lead.e187_day_open_map import days, keep, FEAT, table
    x = keep(e.yahoo("NQ")).iloc[-900:]; A, _ = table("NAS100", x); row = A[A.j == 2].iloc[-3]
    D = days("NAS100", x); i = int(row.i); g = D[i][1]; r = d.read(g, [q for _, q in D[:i]], (9, 14, 16, 18), upto=16)
    assert abs(r["ad"] - row.ad) < 1e-9 and abs(r["rng"] - row.rng) < 1e-9 and r["j"] == 2
