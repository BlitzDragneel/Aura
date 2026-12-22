import json
from edges.siglab import lab, practice

M = 60_000
T0 = 1_797_930_000_000


class FakePx:
    def __init__(self, path, src="x"):
        self.path, self.src = path, src

    def bars(self, sym, a, h):
        return [dict(t=T0 + i * M, o=o, h=hi, l=lo, c=c) for i, (o, hi, lo, c) in enumerate(self.path) if T0 + i * M >= a], self.src


def sig(i=0, sym="XAUUSD", **k):
    return dict(dict(id=f"{sym}-S1-{i}", symbol=sym, setup="S1", side="buy", why="test", state=dict(with_trend=True), logged_ms=T0 - 5 * M,
                     ref_price=4000.0, stop=3990.0, targets=[4005.0, 4010.0], R=10.0, status="open"), **k)


def setup(tmp_path, signals, **k):
    (tmp_path / "siglab").mkdir(exist_ok=True)
    (tmp_path / "siglab" / "signals.json").write_text(json.dumps(dict(signals=signals, **k)))
    return tmp_path


def test_win_loss_and_money(tmp_path):
    r = setup(tmp_path, [sig()])
    up = [(4000, 4001, 3999, 4000), (4000, 4011, 4000, 4010)]
    A = practice.main(r, FakePx(up), T0)
    assert len(A["open"]) == 1 and A["open"][0]["lots"] == 0.01 and not A["closed"]       # never settled on bars before the order
    A = practice.main(r, FakePx(up), T0 + 5 * M)
    t = A["closed"][0]
    assert t["outcome"] == "TP2" and t["usd"] == round((7.5 - 0.2) * 100 * 0.01, 2) and A["balance"] == 1000 + t["usd"]
    assert len(practice.main(r, FakePx(up), T0 + 6 * M)["open"]) == 0                     # same signal is not taken twice


def test_stop_costs_one_percent_plus_spread(tmp_path):
    r = setup(tmp_path, [sig()]); practice.main(r, FakePx([]), T0)
    A = practice.main(r, FakePx([(4000, 4001, 3989, 3990)]), T0 + 5 * M)
    assert A["balance"] == 989.8 and "Stopped out" in A["closed"][0]["why_out"]


def test_limits(tmp_path):
    s = [sig(1), sig(2), sig(3, "XAGUSD", ref_price=60.0, stop=59.0, targets=[61.0]), sig(4, "ETHUSD"), sig(5, "BTCUSD", logged_ms=T0 - 90 * M),
         sig(6, "US30", ref_price=48000.0, stop=47900.0, targets=[48100.0])]
    A = practice.main(setup(tmp_path, s), FakePx([]), T0)
    assert [t["signal"]["symbol"] for t in A["open"]] == ["XAUUSD", "US30"] and A["open"][1]["lots"] == 0.1
    assert "already" in A["skipped"][0]["why"] and "too wide" in A["skipped"][1]["why"] and len(A["skipped"]) == 2


def test_too_late_and_muted(tmp_path):
    r = setup(tmp_path, [sig()]); practice.main(r, FakePx([]), T0)
    A = practice.main(r, FakePx([(4006, 4012, 4005, 4010)]), T0 + 5 * M)
    assert A["balance"] == 1000 and not A["closed"] and "too late" in A["skipped"][0]["why"]
    A = practice.main(setup(tmp_path, [sig(9)], adapt={"S1 with": dict(state="muted")}), FakePx([]), T0)
    assert not A["open"] and "benched" in A["skipped"][-1]["why"]


def test_basis_and_learning():
    b = lab.at_basis([dict(t=0, o=100, h=101, l=99, c=100)], "yahoo-NQ=F-1m minus basis 50.0", 20.0)
    assert b[0]["o"] == 130 and lab.basis_of("okx-perp-1m") is None
    assert practice.size_factor(lab.stats([-1, .5] * 4)) == 0.5 and practice.size_factor(lab.stats([-1, -.8, .3, -1] * 5)) == 0 and practice.size_factor(lab.stats([1] * 7)) == 1


def test_late_feed_never_closes_a_partial_candle():
    t0 = 1_797_930_000_000 - 1_797_930_000_000 % 900_000
    f, _ = lab.frames([dict(t=t0 + i * M, o=1, h=1, l=1, c=1) for i in range(20)])
    assert len(f) == 1
